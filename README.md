# Happy New Year — Cozy Modern Greeting Cards

A static, zero-dependency greeting-cards site built with plain HTML, CSS, vanilla JavaScript, and a stdlib Python 3 generator (`scripts/build.py`). Each recipient gets a tactile envelope cover, a warm stationery card, a subtle individual accent palette, and an optional personal portrait frame.

## Project Structure

```text
happy-new-year/
├── archive/                 # Untouched original 8 HTML cards (used by --verify)
├── assets/
│   ├── css/
│   │   ├── tokens.css       # Shared palette, typography, per-recipient accents
│   │   ├── envelope.css     # Tactile layered envelope cover & flap animation
│   │   └── card.css         # Card layout, photo frame/placeholder, snow, landing
│   ├── images/
│   │   ├── favicon.svg
│   │   ├── og-cover.png     # 1200×630 Open Graph preview image
│   │   └── <slug>/          # Optional portrait.webp for each recipient
│   └── js/
│       └── card.js          # Open/close state machine, snow toggle, sparkles
├── data/
│   └── recipients.json      # Single source of truth for all cards
├── scripts/
│   └── build.py             # Generates HTML pages and runs integrity checks
├── templates/
│   ├── card.html
│   └── index.html
├── index.html               # Privacy-safe landing page (no recipient links/names)
├── <slug>.html              # Generated card page (./ asset prefix)
└── <slug>/index.html        # Clean-URL alias (../ asset prefix)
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

1. Create `assets/images/<new-slug>/.gitkeep` (or place `portrait.webp` there directly).
2. Add a `[data-recipient="<new-accent>"]` accent block in `assets/css/tokens.css` (optional; otherwise defaults to forest green and burgundy).
3. Add a new object to `recipients` in `data/recipients.json` with `slug`, `recipientName`, `envelopeLabel`, `inviteText`, `pageTitle`, `metaDescription`, `accent`, `sealMark`, `fireworks`, `photo`, `heading`, `paragraphs`, `closing`, and `sourceFile` (only needed if `--verify` checks against `archive/`).
4. Run `python3 scripts/build.py`.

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

By default `siteUrl` in `data/recipients.json` is `""`, so `og:image` uses relative paths (`./assets/images/og-cover.png` or `../assets/images/og-cover.png`). Relative paths work everywhere in browsers, though some messaging apps (Telegram, Signal, WhatsApp, iMessage) require an absolute `https://` URL to display preview cards.

Once deployed, set `siteUrl` in `data/recipients.json`:

```json
"siteUrl": "https://<username>.github.io/happy-new-year"
```

Then rebuild and re-verify:

```sh
python3 scripts/build.py && python3 scripts/build.py --verify
```

## Deploying to GitHub Pages

1. Commit the repository to GitHub (e.g., `happy-new-year`). You may exclude `archive/` from deployment or add it to `.gitignore` if you prefer not to host the old HTML copies publicly.
2. In GitHub repository settings, open **Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, select your main branch and `/ (root)` folder, and save.
4. Once live at `https://<username>.github.io/happy-new-year/`, share each recipient's personal link (`/<slug>/` or `/<slug>.html`).
