# Happy New Year — Personalized New Year Greeting Cards

A static, zero-dependency greeting-cards site built with plain HTML, CSS, vanilla JavaScript, and a Python 3 generator (`scripts/build.py`). Each of the 8 recipients has a distinct visual world — custom layout, background, palette, typography, envelope animation, photo-frame design, and Hybrid decorative art (optimized local WebP illustrations + CSS/SVG).

## Project Structure

```text
happy-new-year/
├── archive/                       # Untouched original 8 HTML cards (used by --verify)
├── assets/
│   ├── css/
│   │   ├── base.css               # Shared resets, focus/a11y, state hooks, reduced-motion
│   │   ├── landing.css            # Privacy-safe landing cover styles
│   │   └── themes/<slug>.css      # 8 independent visual worlds
│   ├── images/
│   │   ├── favicon.svg
│   │   ├── og-cover.png           # 1200×630 Open Graph preview image
│   │   ├── decorations/<slug>/    # Optimized decorative WebP spot illustrations
│   │   └── <slug>/                # Drop-in portrait.webp folder for each recipient
│   └── js/
│       └── core.js                # Shared open/close state machine, focus, Escape, ambient toggle, sparks
├── data/
│   └── recipients.json            # Verbatim texts + siteUrl + per-recipient theme config
├── scripts/
│   ├── build.py                   # Generates HTML pages and runs strict --verify checks
│   └── optimize_assets.py         # Pillow WebP resizer/compressor & size-budget reporter
├── templates/
│   ├── index.html                 # Privacy-safe landing page template
│   ├── partials/                  # Shared <head> meta & ambient pause/play toggle
│   └── themes/<slug>.html         # 8 individual card & envelope templates
├── index.html                     # Generated privacy-safe landing page
├── <slug>.html                    # Generated card page (./ asset prefix)
└── <slug>/index.html              # Clean-URL alias (../ asset prefix)
```

## Build & Verify

Generate all 17 HTML files (`index.html`, 8 `<slug>.html`, and 8 `<slug>/index.html`):

```sh
python3 scripts/build.py
```

Verify verbatim text preservation against `archive/`, asset paths, meta tags, and privacy rules:

```sh
python3 scripts/build.py --verify
```

## Replacing Photo Placeholders with Real Portraits

Until a portrait exists, each card renders a styled paper-mat placeholder. No broken `<img>` tags are emitted.

1. Export the photo as WebP (recommended width `800–1200 px`, portrait `4:5` aspect ratio works best).
2. Save it to `assets/images/<slug>/portrait.webp` (for example, `assets/images/nika/portrait.webp`).
3. If faces sit too high or low inside the crop, adjust `photo.objectPosition` for that recipient in `data/recipients.json` (for example, `"50% 15%"` or `"50% 35%"`). You can also adjust `photo.aspectRatio` (default `"4 / 5"`).
4. Rebuild and verify:

```sh
python3 scripts/build.py && python3 scripts/build.py --verify
```

`scripts/build.py` automatically detects `portrait.webp` and switches the card from `.photo-placeholder` to a real `<img>` element.

## Updating Recipient Text

Edit `data/recipients.json` only—do not edit generated HTML files or shared templates:

- `heading`, `paragraphs`, `closing`: card text (keep Ukrainian apostrophes `ʼ` as needed).
- `envelopeLabel`: short line shown on the front of the envelope (e.g., `для Ніки`).
- `inviteText`: call-to-action line below the envelope.
- `pageTitle` / `metaDescription`: short browser title and link-preview summary (do not place greeting body text here).
- `fireworks`: `true` enables the brief warm-gold sparkle burst when the envelope opens.

Note: `python3 scripts/build.py --verify` checks verbatim equality against `archive/<sourceFile>`. If you intentionally change an existing recipient's greeting text later, update or compare knowingly.

## Adding a New Recipient

1. Create `assets/images/<new-slug>/.gitkeep` (or place `portrait.webp` there directly) and optional decorative WebPs under `assets/images/decorations/<new-slug>/`.
2. Create `templates/themes/<new-slug>.html` and `assets/css/themes/<new-slug>.css`.
3. Add a new object to `recipients` in `data/recipients.json` with `slug`, `recipientName`, `envelopeLabel`, `inviteText`, `pageTitle`, `metaDescription`, `accent`, `sealMark`, `fireworks`, `photo`, `heading`, `paragraphs`, `closing`, and `theme` (`template`, `stylesheet`, `colorScheme`, `themeColor`, `googleFontsUrl`, `openDuration`, `closeDuration`, `hasAmbient`, `fireworks`, `decorations`). Include `sourceFile` only if `--verify` should compare against `archive/`.
4. Run `python3 scripts/build.py && python3 scripts/build.py --verify`.

## Local Preview (Simulating GitHub Pages Subpath `/happy-new-year/`)

Serve the parent directory so relative `./` and `../` paths behave identically to GitHub Pages project hosting:

```sh
cd ..
python3 -m http.server 8000
```

Then open:

- Landing page: `http://localhost:8000/happy-new-year/`
- Example card: `http://localhost:8000/happy-new-year/nika.html`
- Clean URL alias: `http://localhost:8000/happy-new-year/nika/`

## Open Graph Previews (`siteUrl`)

`siteUrl` in `data/recipients.json` is set to `"https://fradid.github.io/happy-new-year"` so `og:image` tags emit absolute `https://` URLs for messaging-app link previews (Telegram, Signal, WhatsApp, iMessage). Update it only if you move to a custom domain or different repository, then rebuild:

```sh
python3 scripts/build.py && python3 scripts/build.py --verify
```

## Deploying to GitHub Pages

1. Commit the repository to GitHub (e.g., `happy-new-year`). You may exclude `archive/` from deployment or add it to `.gitignore` if you prefer not to host the old HTML copies publicly.
2. In GitHub repository settings, open **Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, select your main branch and `/ (root)` folder, and save.
4. Once live at `https://<username>.github.io/happy-new-year/`, share each recipient's personal link (`/<slug>/` or `/<slug>.html`).
