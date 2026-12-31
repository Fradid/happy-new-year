#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "recipients.json"
ARCHIVE_DIR = ROOT / "archive"
TEMPLATES_DIR = ROOT / "templates"
PARTIALS_DIR = TEMPLATES_DIR / "partials"
INDEX_TEMPLATE_PATH = TEMPLATES_DIR / "index.html"
HEAD_META_PATH = PARTIALS_DIR / "head_meta.html"
AMBIENT_TOGGLE_PATH = PARTIALS_DIR / "ambient_toggle.html"

MAX_DECOR_BUDGET_KB = 180


class ArchiveExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.active_tag: str | None = None
        self.is_big = False
        self.buf: list[str] = []
        self.headings: list[str] = []
        self.paragraphs: list[str] = []
        self.closings: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag == "h1":
            self.active_tag = "h1"
            self.is_big = False
            self.buf = []
        elif tag == "p":
            classes = (attr_map.get("class") or "").split()
            self.active_tag = "p"
            self.is_big = "big" in classes
            self.buf = []

    def handle_data(self, data: str) -> None:
        if self.active_tag:
            self.buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == self.active_tag:
            text = "".join(self.buf)
            if tag == "h1":
                self.headings.append(text)
            elif self.is_big:
                self.closings.append(text)
            else:
                self.paragraphs.append(text)
            self.active_tag = None
            self.is_big = False
            self.buf = []


class GeneratedPageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title: str | None = None
        self.in_title = False
        self.title_buf: list[str] = []
        self.metas: list[dict[str, str]] = []
        self.links: list[dict[str, str]] = []
        self.scripts: list[dict[str, str]] = []
        self.imgs: list[dict[str, str]] = []
        self.placeholder_count = 0
        self.h1: str | None = None
        self.in_h1 = False
        self.h1_buf: list[str] = []
        self.body_depth = 0
        self.in_body_p = False
        self.body_paragraphs: list[str] = []
        self.in_closing_p = False
        self.closing_text: str | None = None
        self.p_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = {k: (v or "") for k, v in attrs}
        classes = set(d.get("class", "").split())
        if tag == "title":
            self.in_title = True
            self.title_buf = []
        elif tag == "meta":
            self.metas.append(d)
        elif tag == "link":
            self.links.append(d)
        elif tag == "script":
            self.scripts.append(d)
        elif tag == "img":
            self.imgs.append(d)
        elif tag == "h1":
            self.in_h1 = True
            self.h1_buf = []
        elif "photo-placeholder" in classes:
            self.placeholder_count += 1

        if tag in ("div", "section"):
            if self.body_depth > 0:
                self.body_depth += 1
            elif "data-greeting-body" in d or "card__body" in classes:
                self.body_depth = 1
        elif tag == "p":
            if self.body_depth == 1:
                self.in_body_p = True
                self.p_buf = []
            elif "data-greeting-closing" in d or "card__closing" in classes:
                self.in_closing_p = True
                self.p_buf = []

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_buf.append(data)
        if self.in_h1:
            self.h1_buf.append(data)
        if self.in_body_p or self.in_closing_p:
            self.p_buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self.in_title:
            self.title = "".join(self.title_buf)
            self.in_title = False
        elif tag == "h1" and self.in_h1:
            self.h1 = "".join(self.h1_buf)
            self.in_h1 = False
        elif tag == "p":
            if self.in_body_p:
                self.body_paragraphs.append("".join(self.p_buf))
                self.in_body_p = False
            elif self.in_closing_p:
                self.closing_text = "".join(self.p_buf)
                self.in_closing_p = False
        elif tag in ("div", "section") and self.body_depth > 0:
            self.body_depth -= 1


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def render_template(template: str, mapping: dict[str, str]) -> str:
    out = template
    for key, val in mapping.items():
        out = out.replace("{{" + key + "}}", val)
    return out


def og_image_url(site_url: str, prefix: str) -> str:
    base = site_url.strip().rstrip("/")
    if base:
        return f"{base}/assets/images/og-cover.png"
    return f"{prefix}assets/images/og-cover.png"


def build_photo_inner_html(recipient: dict[str, Any], prefix: str) -> tuple[str, bool]:
    photo = recipient["photo"]
    src_rel = photo["src"]
    photo_path = ROOT / src_rel
    aspect = esc(photo.get("aspectRatio", "4 / 5"))
    pos = esc(photo.get("objectPosition", "50% 25%"))
    style_attr = f"--photo-aspect: {aspect}; --photo-position: {pos}"

    if photo_path.is_file():
        return (
            f'<img class="photo-frame__img" src="{esc(prefix + src_rel)}" '
            f'alt="{esc(photo["alt"])}" loading="lazy" decoding="async" '
            f'style="{style_attr}">',
            True,
        )

    label = f"Місце для особистого фото — {recipient['envelopeLabel']}"
    return (
        f'<div class="photo-placeholder" role="img" aria-label="{esc(label)}" '
        f'style="--photo-aspect: {aspect}">'
        f'<span class="photo-placeholder__initial" aria-hidden="true">{esc(recipient["sealMark"])}</span>'
        '<span class="photo-placeholder__mark" aria-hidden="true"></span>'
        '<span class="photo-placeholder__caption">Місце для особистого фото</span>'
        "</div>",
        False,
    )


def build_photo_figure_html(recipient: dict[str, Any], prefix: str) -> tuple[str, bool]:
    inner, has_photo = build_photo_inner_html(recipient, prefix)
    cls = "photo-frame" if has_photo else "photo-frame photo-frame--placeholder"
    return f'<figure class="{cls}">\n  {inner}\n</figure>', has_photo


def build_all() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    year = str(data["year"])
    site_url = str(data.get("siteUrl", ""))
    recipients: list[dict[str, Any]] = data["recipients"]

    index_tpl = INDEX_TEMPLATE_PATH.read_text(encoding="utf-8")
    head_meta_tpl = HEAD_META_PATH.read_text(encoding="utf-8")
    ambient_toggle_html = AMBIENT_TOGGLE_PATH.read_text(encoding="utf-8").strip()

    index_html = render_template(
        index_tpl,
        {
            "year": esc(year),
            "prefix": "./",
            "ogImageUrl": esc(og_image_url(site_url, "./")),
        },
    )
    (ROOT / "index.html").write_text(index_html, encoding="utf-8")

    photo_count = 0
    placeholder_count = 0

    for rec in recipients:
        slug = rec["slug"]
        theme = rec["theme"]
        theme_tpl_path = TEMPLATES_DIR / theme["template"]
        if not theme_tpl_path.is_file():
            raise FileNotFoundError(f"Missing theme template for {slug}: {theme_tpl_path}")
        card_tpl = theme_tpl_path.read_text(encoding="utf-8")

        paragraphs_html = "\n".join(f"            <p>{esc(p)}</p>" for p in rec["paragraphs"])
        has_fw = bool(theme.get("fireworks", rec.get("fireworks", False)))
        fw_canvas_html = (
            '<canvas class="fireworks-canvas" data-fireworks-canvas aria-hidden="true"></canvas>'
            if has_fw
            else ""
        )

        rec_has_photo = False
        for prefix, out_path in (
            ("./", ROOT / f"{slug}.html"),
            ("../", ROOT / slug / "index.html"),
        ):
            out_path.parent.mkdir(parents=True, exist_ok=True)
            photo_inner_html, has_photo = build_photo_inner_html(rec, prefix)
            photo_figure_html, _ = build_photo_figure_html(rec, prefix)
            rec_has_photo = has_photo

            head_meta_html = render_template(
                head_meta_tpl,
                {
                    "year": esc(year),
                    "prefix": prefix,
                    "colorScheme": esc(theme.get("colorScheme", "light")),
                    "themeColor": esc(theme.get("themeColor", "#f6f1e8")),
                    "pageTitle": esc(rec["pageTitle"]),
                    "metaDescription": esc(rec["metaDescription"]),
                    "ogImageUrl": esc(og_image_url(site_url, prefix)),
                    "googleFontsUrl": esc(
                        theme.get(
                            "googleFontsUrl",
                            "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600&display=swap",
                        )
                    ),
                    "themeStylesheet": esc(theme.get("stylesheet", "")),
                },
            )

            mapping = {
                "year": esc(year),
                "prefix": prefix,
                "slug": esc(slug),
                "accent": esc(rec["accent"]),
                "sealMark": esc(rec["sealMark"]),
                "recipientName": esc(rec["recipientName"]),
                "envelopeLabel": esc(rec["envelopeLabel"]),
                "inviteText": esc(rec["inviteText"]),
                "pageTitle": esc(rec["pageTitle"]),
                "metaDescription": esc(rec["metaDescription"]),
                "ogImageUrl": esc(og_image_url(site_url, prefix)),
                "fireworks": "true" if has_fw else "false",
                "fireworksCanvasHtml": fw_canvas_html,
                "openDuration": str(theme.get("openDuration", 720)),
                "closeDuration": str(theme.get("closeDuration", 280)),
                "ambientToggleHtml": ambient_toggle_html if theme.get("hasAmbient", True) else "",
                "headMeta": head_meta_html,
                "heading": esc(rec["heading"]),
                "paragraphsHtml": paragraphs_html,
                "closing": esc(rec["closing"]),
                "photoInnerHtml": photo_inner_html,
                "photoHtml": photo_figure_html,
                "photoStateClass": "photo-frame--filled" if has_photo else "photo-frame--placeholder",
            }
            rendered = render_template(card_tpl, mapping)
            out_path.write_text(rendered, encoding="utf-8")

        if rec_has_photo:
            photo_count += 1
        else:
            placeholder_count += 1

    print(
        f"Built {1 + len(recipients) * 2} HTML files "
        f"({len(recipients)} Phase 2 themes; "
        f"{photo_count} photos, {placeholder_count} placeholders)."
    )


def verify_all() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    site_url = str(data.get("siteUrl", "")).strip()
    recipients: list[dict[str, Any]] = data["recipients"]
    errors: list[str] = []

    def check_local_ref(page_path: Path, ref: str, kind: str) -> None:
        if not ref or ref.startswith(("http://", "https://", "data:", "#", "mailto:")):
            return
        if ref.startswith("/"):
            errors.append(f"{page_path.relative_to(ROOT)}: root-relative {kind} ref {ref!r}")
            return
        target = (page_path.parent / ref).resolve()
        if not target.is_file():
            errors.append(f"{page_path.relative_to(ROOT)}: missing {kind} target {ref!r}")

    expected_files: list[Path] = [ROOT / "index.html"]
    for rec in recipients:
        slug = rec["slug"]
        expected_files.append(ROOT / f"{slug}.html")
        expected_files.append(ROOT / slug / "index.html")

    for p in expected_files:
        if not p.is_file():
            errors.append(f"Missing generated file: {p.relative_to(ROOT)}")

    distinct_titles: dict[str, set[str]] = {}
    all_body_paragraphs = [p for rec in recipients for p in rec["paragraphs"]]

    required_og = {
        "og:type",
        "og:locale",
        "og:title",
        "og:description",
        "og:image",
        "og:image:width",
        "og:image:height",
    }

    for page_path in expected_files:
        if not page_path.is_file():
            continue
        raw = page_path.read_text(encoding="utf-8")
        rel = page_path.relative_to(ROOT)

        if "claude:search" in raw:
            errors.append(f"{rel}: contains claude:search meta tag")
        if "data:image/" in raw:
            errors.append(f"{rel}: contains inline data:image base64 data")
        raw_without_site_url = raw.replace(site_url.rstrip("/") + "/", "") if site_url else raw
        if "/happy-new-year/" in raw_without_site_url:
            errors.append(f"{rel}: contains hardcoded /happy-new-year/ path")
        if re.search(r'(?:href|src|content)="/assets/', raw):
            errors.append(f"{rel}: contains root-relative /assets/ path")
        if re.search(r"\{\{[a-zA-Z0-9_]+\}\}", raw):
            errors.append(f"{rel}: contains unresolved template placeholder")

        parsed = GeneratedPageParser()
        parsed.feed(raw)

        if not parsed.title or not parsed.title.strip():
            errors.append(f"{rel}: missing <title>")
        else:
            distinct_titles.setdefault(parsed.title, set()).add(str(rel))

        meta_names = {m.get("name", ""): m.get("content", "") for m in parsed.metas if m.get("name")}
        meta_props = {m.get("property", ""): m.get("content", "") for m in parsed.metas if m.get("property")}

        if not meta_names.get("description", "").strip():
            errors.append(f"{rel}: missing or empty meta description")
        if meta_names.get("twitter:card") != "summary_large_image":
            errors.append(f"{rel}: missing twitter:card=summary_large_image")

        for og in required_og:
            if not meta_props.get(og, "").strip():
                errors.append(f"{rel}: missing or empty {og}")

        og_img = meta_props.get("og:image", "")
        if og_img and not og_img.startswith(("http://", "https://")):
            check_local_ref(page_path, og_img, "og:image")

        all_meta_values = [m.get("content", "") for m in parsed.metas]
        for body_p in all_body_paragraphs:
            snippet = body_p[:40]
            if snippet and any(snippet in val for val in all_meta_values):
                errors.append(f"{rel}: greeting body leaked into <meta>: {snippet!r}")

        for ln in parsed.links:
            if ln.get("rel") in {"stylesheet", "icon"}:
                check_local_ref(page_path, ln.get("href", ""), ln.get("rel", "link"))

        for sc in parsed.scripts:
            check_local_ref(page_path, sc.get("src", ""), "script")

        for im in parsed.imgs:
            src = im.get("src", "")
            if src.startswith("data:image/"):
                errors.append(f"{rel}: inline base64 img")
            else:
                check_local_ref(page_path, src, "img")

    expected_title_count = 1 + len(recipients)
    if len(distinct_titles) != expected_title_count:
        errors.append(
            f"Expected {expected_title_count} unique page titles across landing + recipients, "
            f"got {len(distinct_titles)}: {sorted(distinct_titles)}"
        )

    index_raw = (ROOT / "index.html").read_text(encoding="utf-8") if (ROOT / "index.html").is_file() else ""
    for rec in recipients:
        for needle in (rec["recipientName"], rec["envelopeLabel"], f'{rec["slug"]}.html', f'{rec["slug"]}/'):
            if needle in index_raw:
                errors.append(f"index.html leaks recipient info: {needle!r}")

    verbatim_ok = 0
    for rec in recipients:
        slug = rec["slug"]
        src_name = rec.get("sourceFile")
        if not src_name:
            continue
        arch_path = ARCHIVE_DIR / src_name
        if not arch_path.is_file():
            errors.append(f"{slug}: missing archive source {src_name!r}")
            continue

        arch_parser = ArchiveExtractor()
        arch_parser.feed(arch_path.read_text(encoding="utf-8"))
        if len(arch_parser.headings) != 1 or len(arch_parser.closings) != 1:
            errors.append(f"{slug}: unexpected archive structure in {src_name!r}")
            continue

        exp_h = arch_parser.headings[0]
        exp_ps = arch_parser.paragraphs
        exp_c = arch_parser.closings[0]

        if rec["heading"] != exp_h:
            errors.append(f"data/recipients.json [{slug}]: heading mismatch vs archive")
        if rec["paragraphs"] != exp_ps:
            errors.append(f"data/recipients.json [{slug}]: paragraphs mismatch vs archive")
        if rec["closing"] != exp_c:
            errors.append(f"data/recipients.json [{slug}]: closing mismatch vs archive")

        for out_path in (ROOT / f"{slug}.html", ROOT / slug / "index.html"):
            if not out_path.is_file():
                continue
            gp = GeneratedPageParser()
            gp.feed(out_path.read_text(encoding="utf-8"))
            rel = out_path.relative_to(ROOT)
            if gp.h1 != exp_h:
                errors.append(f"{rel}: heading mismatch\n  got: {gp.h1!r}\n  exp: {exp_h!r}")
            elif gp.body_paragraphs != exp_ps:
                errors.append(
                    f"{rel}: paragraphs mismatch\n  got: {gp.body_paragraphs!r}\n  exp: {exp_ps!r}"
                )
            elif gp.closing_text != exp_c:
                errors.append(
                    f"{rel}: closing mismatch\n  got: {gp.closing_text!r}\n  exp: {exp_c!r}"
                )
            else:
                verbatim_ok += 1

            has_real_photo = (ROOT / rec["photo"]["src"]).is_file()
            if has_real_photo:
                if gp.placeholder_count != 0:
                    errors.append(f"{rel}: real photo exists but placeholder still rendered")
            else:
                if gp.placeholder_count != 1:
                    errors.append(f"{rel}: expected exactly 1 photo placeholder, got {gp.placeholder_count}")

        decor_bytes = 0
        for d_rel in rec.get("theme", {}).get("decorations", []):
            d_path = ROOT / d_rel
            if not d_path.is_file():
                errors.append(f"{slug}: missing decorative asset {d_rel!r}")
            else:
                decor_bytes += d_path.stat().st_size
        if decor_bytes > MAX_DECOR_BUDGET_KB * 1024:
            errors.append(
                f"{slug}: decorative raster payload {decor_bytes / 1024:.1f} KB exceeds {MAX_DECOR_BUDGET_KB} KB budget"
            )

    if errors:
        print(f"VERIFICATION FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"VERIFY OK: {len(expected_files)} HTML files checked, "
        f"{len(distinct_titles)} distinct titles (index + {len(recipients)} recipients), "
        f"{verbatim_ok}/{len(recipients) * 2} card outputs match archive verbatim, "
        f"1 placeholder/photo per card, all local refs & decor budgets OK."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and verify happy-new-year static site.")
    parser.add_argument("--verify", action="store_true", help="Verify generated HTML outputs.")
    args = parser.parse_args()
    if args.verify:
        return verify_all()
    build_all()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
