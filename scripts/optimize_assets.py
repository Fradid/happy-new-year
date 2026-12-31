#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DECOR_DIR = ROOT / "assets" / "images" / "decorations"

SPECS: dict[str, dict[str, int]] = {
    "nika/teapot-cup": {"max_dim": 720, "budget_kb": 85},
    "nika/sleeping-cat": {"max_dim": 420, "budget_kb": 45},
    "mother/montenegro-peaks": {"max_dim": 1400, "budget_kb": 140},
    "mother/alpine-blossom": {"max_dim": 420, "budget_kb": 45},
    "yulia/highland-vignette": {"max_dim": 720, "budget_kb": 85},
    "yulia/meadow-clover": {"max_dim": 420, "budget_kb": 45},
    "sofiia/hygge-candle-mug": {"max_dim": 720, "budget_kb": 85},
    "padliuntii/alpine-car-spot": {"max_dim": 720, "budget_kb": 85},
}


def save_optimized_webp(src: Path, dest: Path, max_dim: int, budget_kb: int) -> tuple[int, int, int, int]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
        img = im.convert("RGBA" if has_alpha else "RGB")
        w, h = img.size
        scale = min(1.0, max_dim / max(w, h))
        if scale < 1.0:
            img = img.resize((round(w * scale), round(h * scale)), Image.Resampling.LANCZOS)

        chosen_q = 82
        data_bytes = b""
        import io
        for q in (84, 80, 76, 72, 68, 62, 56):
            buf = io.BytesIO()
            img.save(buf, format="WEBP", quality=q, method=6)
            data_bytes = buf.getvalue()
            chosen_q = q
            if len(data_bytes) <= budget_kb * 1024:
                break

        dest.write_bytes(data_bytes)
        return img.size[0], img.size[1], len(data_bytes), chosen_q


def main() -> int:
    parser = argparse.ArgumentParser(description="Optimize raw decorative illustrations to local WebP.")
    parser.add_argument("pairs", nargs="*", help="Mappings in the form <slug>/<name>=<raw-image-path>")
    args = parser.parse_args()

    if not args.pairs:
        print("Reporting existing decorative WebP assets:")
        total = 0
        for key, spec in SPECS.items():
            p = DECOR_DIR / f"{key}.webp"
            if p.is_file():
                kb = p.stat().st_size / 1024
                total += kb
                status = "OK" if kb <= spec["budget_kb"] else "OVER"
                with Image.open(p) as im:
                    print(f"  [{status}] {key}.webp — {im.size[0]}x{im.size[1]}, {kb:.1f} KB (budget {spec['budget_kb']} KB)")
            else:
                print(f"  [MISSING] {key}.webp")
        print(f"Total decorative WebP size: {total:.1f} KB")
        return 0

    exit_code = 0
    for item in args.pairs:
        if "=" not in item:
            print(f"Invalid mapping (expected key=path): {item}", file=sys.stderr)
            return 1
        key, raw_path_str = item.split("=", 1)
        if key not in SPECS:
            print(f"Unknown asset key {key!r}. Allowed: {', '.join(SPECS)}", file=sys.stderr)
            return 1
        src = Path(raw_path_str)
        if not src.is_file():
            print(f"Source file not found: {src}", file=sys.stderr)
            return 1
        spec = SPECS[key]
        dest = DECOR_DIR / f"{key}.webp"
        w, h, nbytes, q = save_optimized_webp(src, dest, spec["max_dim"], spec["budget_kb"])
        kb = nbytes / 1024
        ok = kb <= spec["budget_kb"]
        if not ok:
            exit_code = 1
        print(f"{'OK' if ok else 'WARN'} {dest.relative_to(ROOT)} — {w}x{h}, {kb:.1f} KB, q={q} (budget {spec['budget_kb']} KB)")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
