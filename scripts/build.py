#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "recipients.json"
ARCHIVE_DIR = ROOT / "archive"
CARD_TEMPLATE_PATH = ROOT / "templates" / "card.html"
INDEX_TEMPLATE_PATH = ROOT / "templates" / "index.html"

PINE_MOTIF_SVG = (
    '<svg class="photo-placeholder__motif" viewBox="0 0 80 20" fill="none" '
    'aria-hidden="true">'
    '<path d="M4 10h24M52 10h24" stroke="currentColor" stroke-width="1" stroke-opacity="0.7"/>'
    '<path d="M40 2l1.6 6.4L48 10l-6.4 1.6L40 18l-1.6-6.4L32 10l6.4-1.6Z" fill="currentColor"/>'
    '<circle cx="29" cy="10" r="1.2" fill="currentColor" fill-opacity="0.6"/>'
    '<circle cx="51" cy="10" r="1.2" fill="currentColor" fill-opacity="0.6"/>'
    '</svg>'
)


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
        elif tag == "div":
            if self.body_depth > 0:
                self.body_depth += 1
            elif "card__body" in classes:
                self.body_depth = 1
        elif tag == "p":
            if self.body_depth == 1:
                self.in_body_p = True
                self.p_buf = []
            elif "card__closing" in classes:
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
        elif tag == "div" and self.body_depth > 0:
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


def build_photo_html(recipient: dict[str, Any], prefix: str) -> str:
    photo = recipient["photo"]
    src_rel = photo["src"]
    photo_path = ROOT / src_rel
    aspect = esc(photo.get("aspectRatio", "4 / 5"))
    pos = esc(photo.get("objectPosition", "50% 25%"))
    style_attr = f"--photo-aspect: {aspect}; --photo-position: {pos}"

    if photo_path.is_file():
        return (
            '<figure class="photo-frame">\n'
            f'  <img class="photo-frame__img" src="{esc(prefix + src_rel)}" '
            f'alt="{esc(photo["alt"])}" loading="lazy" decoding="async" '
            f'style="{style_attr}">\n'
            "</figure>"
        )

    label = f"Місце для особистого фото — {recipient['envelopeLabel']}"
    return (
        '<figure class="photo-frame photo-frame--placeholder">\n'
        f'  <div class="photo-placeholder" role="img" aria-label="{esc(label)}" '
        f'style="--photo-aspect: {aspect}">\n'
        f'    <span class="photo-placeholder__initial" aria-hidden="true">{esc(recipient["sealMark"])}</span>\n'
        f"    {PINE_MOTIF_SVG}\n"
        '    <span class="photo-placeholder__caption">Місце для особистого фото</span>\n'
        "  </div>\n"
        "</figure>"
    )


def build_all() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    year = str(data["year"])
    site_url = str(data.get("siteUrl", ""))
    recipients = data["recipients"]

    card_tpl = CARD_TEMPLATE_PATH.read_text(encoding="utf-8")
    index_tpl = INDEX_TEMPLATE_PATH.read_text(encoding="utf-8")

    index_html = render_template(
        index_tpl,
        {
            "prefix": "./",
            "year": esc(year),
            "ogImageUrl": esc(og_image_url(site_url, "./")),
        },
    )
    (ROOT / "index.html").write_text(index_html, encoding="utf-8")

    built_photos = 0
    placeholders = 0

    for rec in recipients:
        slug = rec["slug"]
        photo_exists = (ROOT / rec["photo"]["src"]).is_file()
        if photo_exists:
            built_photos += 1
        else:
            placeholders += 1

        paragraphs_html = "\n            ".join(
            f"<p>{esc(p)}</p>" for p in rec["paragraphs"]
        )
        fw_canvas = (
            '<canvas class="fireworks-canvas" data-fireworks-canvas aria-hidden="true"></canvas>'
            if rec.get("fireworks")
            else ""
        )

        for out_path, prefix in (
            (ROOT / f"{slug}.html", "./"),
            (ROOT / slug / "index.html", "../"),
        ):
            out_path.parent.mkdir(parents=True, exist_ok=True)
            rendered = render_template(
                card_tpl,
                {
                    "prefix": prefix,
                    "slug": esc(slug),
                    "accent": esc(rec["accent"]),
                    "fireworks": "true" if rec.get("fireworks") else "false",
                    "pageTitle": esc(rec["pageTitle"]),
                    "metaDescription": esc(rec["metaDescription"]),
                    "ogImageUrl": esc(og_image_url(site_url, prefix)),
                    "year": esc(year),
                    "recipientName": esc(rec["recipientName"]),
                    "envelopeLabel": esc(rec["envelopeLabel"]),
                    "inviteText": esc(rec["inviteText"]),
                    "sealMark": esc(rec["sealMark"]),
                    "heading": esc(rec["heading"]),
                    "paragraphsHtml": paragraphs_html,
                    "photoHtml": build_photo_html(rec, prefix),
                    "closing": esc(rec["closing"]),
                    "fireworksCanvasHtml": fw_canvas,
                },
            )
            out_path.write_text(rendered, encoding="utf-8")

    total_pages = 1 + len(recipients) * 2
    print(
        f"Built {total_pages} HTML files "
        f"({len(recipients)} recipients, {built_photos} photos, {placeholders} placeholders)."
    )


def verify_all() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    site_url = str(data.get("siteUrl", "")).strip().rstrip("/")
    recipients = data["recipients"]
    errors: list[str] = []

    def check_local_ref(page_path: Path, ref: str, kind: str) -> None:
        if not ref or ref.startswith(("http://", "https://", "data:", "#")):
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

    missing = [p for p in expected_files if not p.is_file()]
    for p in missing:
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

        parsed = GeneratedPageParser()
        parsed.feed(raw)

        if not parsed.title or not parsed.title.strip():
            errors.append(f"{rel}: missing <title>")
        else:
            distinct_titles.setdefault(parsed.title, set()).add(str(rel))

        meta_names = {m.get("name", ""): m.get("content", "") for m in parsed.metas if m.get("name")}
        meta_props = {m.get("property", ""): m.get("content", "") for m in parsed.metas if m.get("property")}

        desc = meta_names.get("description", "").strip()
        if not desc:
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
                errors.append(f"index.html: leaked recipient info {needle!r}")

    verbatim_ok = 0
    for rec in recipients:
        slug = rec["slug"]
        src_file = ARCHIVE_DIR / rec["sourceFile"]
        if not src_file.is_file():
            errors.append(f"Missing archive file: {src_file.relative_to(ROOT)}")
            continue
        arch = ArchiveExtractor()
        arch.feed(src_file.read_text(encoding="utf-8"))
        if len(arch.headings) != 1 or len(arch.closings) != 1:
            errors.append(f"Archive {rec['sourceFile']}: unexpected h1/closing count")
            continue

        orig_h1 = arch.headings[0]
        orig_ps = arch.paragraphs
        orig_big = arch.closings[0]

        if rec["heading"] != orig_h1:
            errors.append(f"data/recipients.json [{slug}]: heading mismatch vs archive")
        if rec["paragraphs"] != orig_ps:
            errors.append(f"data/recipients.json [{slug}]: paragraphs mismatch vs archive")
        if rec["closing"] != orig_big:
            errors.append(f"data/recipients.json [{slug}]: closing mismatch vs archive")

        for gen_path in (ROOT / f"{slug}.html", ROOT / slug / "index.html"):
            if not gen_path.is_file():
                continue
            gp = GeneratedPageParser()
            gp.feed(gen_path.read_text(encoding="utf-8"))
            rel = gen_path.relative_to(ROOT)
            if gp.h1 != orig_h1:
                errors.append(f"{rel}: heading mismatch vs archive ({gp.h1!r} != {orig_h1!r})")
            if gp.body_paragraphs != orig_ps:
                errors.append(f"{rel}: body paragraphs mismatch vs archive")
            if gp.closing_text != orig_big:
                errors.append(f"{rel}: closing mismatch vs archive ({gp.closing_text!r} != {orig_big!r})")
            if (
                gp.h1 == orig_h1
                and gp.body_paragraphs == orig_ps
                and gp.closing_text == orig_big
            ):
                verbatim_ok += 1

    if errors:
        print(f"VERIFICATION FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"VERIFY OK: {len(expected_files)} HTML files checked, "
        f"{len(distinct_titles)} distinct titles (index + {len(recipients)} recipients), "
        f"{verbatim_ok}/{len(recipients) * 2} card outputs match archive verbatim, "
        "all local refs resolve, zero leaks or legacy markup."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and verify New Year greeting cards.")
    parser.add_argument("--verify", action="store_true", help="Verify generated HTML against archive and constraints.")
    args = parser.parse_args()

    if args.verify:
        return verify_all()
    build_all()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
