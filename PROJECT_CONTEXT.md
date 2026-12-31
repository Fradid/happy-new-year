# PROJECT_CONTEXT.md

Complete handoff context for continuing `happy-new-year` Phase 2 without repeating the initial audit or losing decisions.

---

## 1. Project Overview

- **Purpose:** A personalized static New Year (`2027`) greeting-cards website for 9 family members and close friends, designed to feel like opening a thoughtfully crafted personal gift via a messenger link rather than visiting a generic web page.
- **Language rules:** All user-facing content (greetings, titles, buttons, labels, placeholders, metadata, landing page) must stay in **Ukrainian**. Code, identifiers, filenames, and technical docs use **English**.
- **Audience & experience:** Primarily opened on mobile phones through messaging apps (Telegram, Viber, WhatsApp, iMessage), plus tablets and desktops. Direct per-recipient links are private; the root landing page must not expose recipient names or link to individual cards.
- **Hosting platform:** GitHub Pages project subpath hosting (`/happy-new-year/`). Remote repository: `https://github.com/Fradid/happy-new-year.git` (branch `main`). Verified live URL: `https://fradid.github.io/happy-new-year/`. Every generated page must work cleanly under `/happy-new-year/` without hardcoded root-relative paths (`/assets/...`).
- **Current stack:** Pure HTML5, CSS3, and vanilla JavaScript (zero npm packages, zero runtime frameworks) plus a Python 3 stdlib generator (`scripts/build.py`; Pillow has native WebP support and is used for `assets/images/og-cover.png` and optimizing Phase 2 decorative assets).
- **Design evolution:**
  - **Phase 1 (implemented, commit `3aad8b7`):** Unified Cozy Modern design system (warm ivory `#f6f1e8`, deep forest green `#234236`, burgundy `#6e2c34`, `Cormorant Garamond` + `Manrope`), subtle per-recipient accent tints, accessible 3D envelope, static generator, dual URLs, OG metadata, and placeholders.
  - **Phase 2 (implemented & verified locally, uncommitted):** All 9 recipient cards rebuilt as genuinely distinct visual worlds using the **Hybrid illustration approach** (7 optimized local WebP decorative illustrations + custom inline SVG/CSS, typography, layouts, envelopes, and photo frames). Phase 1 legacy files removed after confirming zero dependencies. See Section 4, `phase2_concepts.md`, and `README.md`.

---

## 2. Current Project Status

### Implemented and tested (Phase 2 complete locally for all 9 recipients, uncommitted on top of `98f7740`)
- Untouched original 9 HTML files remain in `archive/` (including restored `archive/З Новим роком, Улю!.html`, added as ninth recipient `ulia` / `Уля`).
- Single source of truth `data/recipients.json` holds verbatim Ukrainian greeting texts, `siteUrl: "https://fradid.github.io/happy-new-year"`, `photo` settings, and per-recipient `theme` metadata (`template`, `stylesheet`, `colorScheme`, `themeColor`, `googleFontsUrl`, `openDuration`, `closeDuration`, `hasAmbient`, `fireworks`, `decorations[]`).
- Modular Phase 2 architecture implemented: `assets/css/base.css`, `assets/css/landing.css`, `assets/js/core.js`, `templates/partials/{head_meta,ambient_toggle}.html`, `templates/themes/<slug>.html` (×9), `assets/css/themes/<slug>.css` (×9), and `scripts/optimize_assets.py`.
- **7 optimized local decorative WebP assets** in `assets/images/decorations/` (`304.9 KB` total; 5 watercolor cutouts converted to transparent RGBA WebPs with `numpy` flood-fill masking so no paper box edges appear):
  - `nika/sleeping-cat.webp` (`265×151`, `10.5 KB` RGBA) — paired with a custom inline SVG terracotta teapot & steaming cup (original AI `teapot-cup` generation hit a 429 quota error and was cleanly substituted with inline vector art + CSS steam).
  - `mother/montenegro-peaks.webp` (`1344×756`, `124.3 KB`) & `mother/alpine-blossom.webp` (`182×252`, `11.9 KB` RGBA).
  - `yulia/highland-vignette.webp` (`498×361`, `55.7 KB` RGBA) & `yulia/meadow-clover.webp` (`143×198`, `7.6 KB` RGBA).
  - `sofiia/hygge-candle-mug.webp` (`466×457`, `59.2 KB` RGBA).
  - `padliuntii/alpine-car-spot.webp` (`720×405`, `35.7 KB`).
- **Phase 1 legacy cleanup complete:** Confirmed zero references across all 17 generated HTML files, removed `LEGACY_CARD_TEMPLATE_PATH` fallback from `scripts/build.py`, and deleted `assets/css/tokens.css`, `assets/css/envelope.css`, `assets/css/card.css`, `assets/js/card.js`, and `templates/card.html`.
- **What was tested:**
  - `python3 scripts/build.py && python3 scripts/build.py --verify` exited `0`: `19 HTML files checked, 10 distinct titles (index + 9 recipients), 18/18 card outputs match archive verbatim, 1 placeholder/photo per card, all local refs & decor budgets OK`.
  - Local HTTP subpath check (`http://127.0.0.1:8767/happy-new-year/`): `19 routes, 20 unique local assets, 0 errors`.
  - Headless Chrome (CDP) checks passed for `ulia/` and `ulia.html` (open, focus handoff, `1` `.photo-placeholder`, `0` broken images, fireworks canvas active, ambient toggle, close button + focus return, `Escape` close, `prefers-reduced-motion: reduce`, zero horizontal overflow and `.ambient-toggle` inside bounds across `320×640`, `390×844`, `768×1024`, and `1440×900`, `0` console errors, `0` failed local requests), plus quick smoke check across the other 8 cards.
  - Note: in closed-envelope quick smoke checks, `loading="lazy"` decorative `<img>` tags inside hidden (`display: none`) card views report `naturalWidth === 0` until opened; all 20 unique local assets were verified HTTP `200`, and all 8 cards had already passed full open-state Chrome checks in the Phase 2 audit.
  - Visual screenshot review caught and fixed: `marta` envelope label contrast (`#242640` on ivory) & stamp placement, `padliuntii` tachometer `2027` placement below the needle hub, mobile `ALPINE STAGE` stripe width, car image edge mask fade, `mother` contour bounds (`inset: 0`) & `.ambient-toggle` right margin at `390px` (re-verified `right: 378 / 390` across all 8 cards), and transparent RGBA cutouts for all 5 light watercolor spot illustrations.

### Remaining before / after deployment
- **Git commit & push:** Changes are currently uncommitted locally per user instructions. Commit and push to `origin/main` to publish Phase 2 to `https://fradid.github.io/happy-new-year/`.
- **Real personal photos:** All 8 cards currently display intentional placeholders (`0` `portrait.webp` files on disk). Drop photos into `assets/images/<slug>/portrait.webp` when ready and rerun `python3 scripts/build.py && python3 scripts/build.py --verify`.
- **Deferred greeting motifs:** `«нона»` (`nika`) and `«володька»` (`sofiia`) remain verbatim in text and intentionally omitted from decorative illustrations pending clarification.
- **Live post-push checks & real devices:** Verify live GitHub Pages URLs and Telegram/Viber/WhatsApp OG link previews after pushing; test on physical iOS Safari / Android Chrome / in-app browsers.

### Current Project Structure
```text
happy-new-year/
├── PROJECT_CONTEXT.md                # This handoff document
├── phase2_concepts.md                # Phase 2 visual worlds & final implementation notes
├── README.md                         # Project usage & deployment guide
├── index.html                        # Generated privacy-safe landing cover
├── <slug>.html                       # Generated card pages (./ asset prefix)
├── <slug>/index.html                 # Generated clean-URL aliases (../ asset prefix)
├── archive/                          # Original 8 untouched HTML files (for --verify)
├── data/
│   └── recipients.json               # Verbatim texts + siteUrl + per-recipient theme config
├── templates/
│   ├── index.html                    # Landing page template
│   ├── partials/
│   │   ├── head_meta.html            # Shared SEO, OG, favicon, font, and <noscript> tags
│   │   └── ambient_toggle.html       # Accessible pause/play ambient toggle
│   └── themes/<slug>.html            # 8 distinct semantic card & envelope templates
├── scripts/
│   ├── build.py                      # Zero-dep static generator + strict --verify checker
│   └── optimize_assets.py            # Pillow WebP resizer/compressor + size-budget report
└── assets/
    ├── css/
    │   ├── base.css                  # Shared resets, focus/a11y, state hooks, reduced-motion
    │   ├── landing.css               # Standalone landing page styles
    │   └── themes/<slug>.css         # 8 independent visual worlds
    ├── js/
    │   └── core.js                   # State machine, focus handoff, Escape, ambient toggle, sparks
    └── images/
        ├── favicon.svg               # Forest-green/gold star favicon
        ├── og-cover.png              # 1200×630 Open Graph preview image
        ├── decorations/<slug>/       # 7 optimized local decorative WebP assets (304.9 KB total)
        └── <slug>/.gitkeep           # Drop-in folders for portrait.webp
```

### Existing Commands
```sh
python3 scripts/build.py            # Generate index.html + 8 <slug>.html + 8 <slug>/index.html
python3 scripts/build.py --verify   # Assert verbatim match vs archive/, asset resolution, meta & privacy checks
```
Local preview simulating GitHub Pages subpath hosting (run from parent directory of `happy-new-year/`):
```sh
python3 -m http.server 8000
# Open http://localhost:8000/happy-new-year/ and /happy-new-year/nika/ or /nika.html
```

---

## 3. Recipients and Original Content

Original untouched greeting files live in `archive/` (and include the old inline base64 256×256 Fluent-style 3D WebP stickers, removed in Phase 1). Extracted verbatim greeting content lives in `data/recipients.json` (do not duplicate full greeting texts here).

| Slug | Recipient | Envelope label | Original archive file | Original `FW` flag | Original archive stickers |
| --- | --- | --- | --- | --- | --- |
| `nika` | Ніка | `для Ніки` | `archive/З Новим роком, Ніко!.html` | `0` | dog, cat, teacup |
| `marta` | Марта | `для Марти` | `archive/З Новим роком, Марто!.html` | `0` | cat, dog, star |
| `mother` | Мама | `для мами` | `archive/З Новим роком, мамо!.html` | `0` | airplane, mountain, blossom |
| `father` | Тато | `для тата` | `archive/З Новим роком, тату!.html` | `1` | champagne glasses, tree, fireworks |
| `sister` | Сестричка | `для сестрички` | `archive/З Новим роком, сестричко!.html` | `0` | lipstick, dress, handbag |
| `yulia` | Юля | `для Юлі` | `archive/З Новим роком, Юлю!.html` | `0` | hamster, cow, horse |
| `sofiia` | Софійка | `для Софійки` | `archive/З Новим роком, Софійко!.html` | `0` | coffee cup, teddy bear, candle |
| `padliuntii` | Падлюнтій | `для Падлюнтія` | `archive/З Новим роком, Падлюнтію!.html` | `1` | snowboarder, red car, mountain |
| `ulia` | Уля | `для Улі` | `archive/З Новим роком, Улю!.html` | `1` | lemon, party face, party popper |

### Verbatim Preservation Mechanism
- Each recipient entry in `data/recipients.json` stores `sourceFile` (filename in `archive/`), `heading`, `paragraphs[]`, and `closing`.
- `python3 scripts/build.py --verify` parses the original `archive/<sourceFile>` HTML (`<h1>`, `<p>`, `<p class="big">`) and asserts exact Unicode equality against both `<slug>.html` and `<slug>/index.html`.
- Preserve Ukrainian apostrophe `ʼ` (`U+02BC`), curly quotes `“...”` (`sofiia`) vs guillemets `«...»` (`marta`, `sister`), lowercase style, punctuation, `ахах`, `)`, and emojis including variation selectors (`U+FE0F`) and skin-tone modifier (`🫶🏽` in `yulia`).
- Original `archive/*.html` files also had leftover `<meta name="claude:search">` tags; never reintroduce them.

---

## 4. Phase 2 — Approved Final Decisions (Source: `phase2_concepts.md`)

### Confirmed Design Direction
- **All 8 visual worlds are implemented and verified locally.** Phase 1 legacy files (`tokens.css`, `envelope.css`, `card.css`, `card.js`, `templates/card.html`) have been removed after confirming zero remaining dependencies.
- **Hybrid illustration approach approved:** Combine custom AI-generated **decorative** illustrations (optimized local WebP assets; zero personal portraits!) with tailored CSS/SVG elements, typography, textures, and individual layouts.
- **Refined recipient-specific decisions:**
  - **Ніка (`nika`):** Keep Cozy Tea Room & Vintage Thrift Boutique (matcha cream, terracotta, oolong brown), tea elements, vintage details, and cat-inspired motifs (supported by `як в котиків`, `киця`). **Do NOT incorporate the ambiguous reference to `«нона»` yet** (awaiting separate clarification).
  - **Марта (`marta`):** Keep Celestial Twilight Travel Postcard (indigo-violet, lavender, ivory, champagne-gold) with celestial, travel, photography, and creative-progress atmosphere.
  - **Мама (`mother`):** Keep Montenegro & 4000 m Alpine Travel Poster. Overall atmosphere must be **warm, uplifting, adventurous, and emotionally positive** — avoid an overly dark or serious look; communicate freedom, gratitude, family, and shared memories.
  - **Тато (`father`):** Keep Midnight Navy & Brass Gala Invitation with elegant Art Deco details, brass accents, and festive fireworks. **Do not invent personal hobbies or interests.**
  - **Сестричка (`sister`):** Keep Parisian Fashion Editorial (blush, pearl, rose-gold, berry) with a **festive New Year atmosphere**. Must feel like a **personal celebration, NOT a cosmetics or fashion brand website**.
  - **Юля (`yulia`):** Keep Scottish Highlands Meadow & Fairy Farm with watercolor storybook atmosphere, animals, nature, travel, and winter-sports references.
  - **Софійка (`sofiia`):** Keep Cozy Hygge Room & Fairy-Light Scrapbook. Keep the `100K` Brawl Stars reference as a **small, playful decorative detail** rather than the main visual focus. **Do NOT incorporate the ambiguous reference to `«володька»` yet** (awaiting separate clarification).
  - **Падлюнтій (`padliuntii`):** Keep Midnight Motorsport & Alpine Night Drive with cars, **BMW-related humor**, mountains, and snowboarding. Keep **playful personality and humor**; avoid making it look like a serious professional racing website.
- Preserve all 8 existing English slugs, dual URL formats (`/slug/` and `/slug.html`), privacy-safe `index.html`, verbatim Ukrainian texts, GitHub Pages compatibility, accessibility, reduced motion, and exactly one personal-photo placeholder per card.
- Original 8 HTML files stay untouched in `archive/`.
- Live GitHub Pages base URL verified as `https://fradid.github.io/happy-new-year` (no custom `CNAME` active).

### Deferred References (Do Not Incorporate Visually Yet)
1. **Ніка (`nika`) — `«нона»`:** Will be clarified separately by the user. Preserve verbatim in the greeting text; do not invent details or build visual motifs around it yet.
2. **Софійка (`sofiia`) — `«володька»`:** Will be clarified separately by the user. Preserve verbatim in the greeting text; do not invent details or build visual motifs around it yet.

### Visual Worlds Summary (Full Detail in `phase2_concepts.md`)
1. **`nika` — «Затишна чайна кімната»:** Matcha cream/terracotta/oolong; sunlit asymmetric scrapbook + tilted taped Polaroid; `Cormorant Garamond` + `Manrope` + `Caveat`; craft tea-pouch envelope; AI teapot/cup + curled cat + CSS/SVG sunbeams/tag/tape.
2. **`marta` — «Зоряна листівка з подорожі»:** Twilight indigo-violet/lavender/ivory/champagne-gold; horizontal airmail postcard → split twilight gallery; `Playfair Display` + `Onest` + `IBM Plex Mono`; airmail envelope + star seal; 35mm film-strip frame; crisp CSS/SVG constellations, stamp, horizon pets.
3. **`mother` — «Гірська листівка з Чорногорії · 4000 м»:** Bright Adriatic morning teal/limestone cream/sunrise apricot (warm & uplifting); full-bleed mountain panorama + expedition journal; `Lora` + `Manrope`; contour-lined travel-folio + brass compass seal; vintage postcard frame (`4000 m` stamp); AI karst mountain panorama + alpine blossom + CSS/SVG contours/paper-plane arc.
4. **`father` — «Нічний новорічний салют»:** Midnight navy/brushed brass/champagne ivory; monumental Art Deco gala poster framing shorter greeting; `Cormorant Garamond` + `Manrope`; tuxedo-fold envelope + crest seal `Т`; double-brass gallery frame; CSS/SVG Art Deco + restrained gold fireworks canvas.
5. **`sister` — «Б'юті-едіторіал / Глянцевий журнал»:** Luminous blush-pearl/alabaster/rose-gold/berry; personal festive magazine spread (`ОСОБИСТИЙ ВИПУСК · 2027`, never brand/ad-like); `Playfair Display` italic + `Manrope`; blush ribbon letterfold + pearl seal; crop-marked portrait mat + sparkles; crisp CSS/SVG.
6. **`yulia` — «Шотландські пагорби та казкова ферма»:** Highland moss sage/oat cream/tartan pine/buttercup gold; watercolor rolling hills + rounded storybook sheet; `Lora` + `Comfortaa` + `Manrope`; botanical sage tartan-trimmed envelope; wooden-pinned polaroid; AI Highland cow & capybara watercolor + clover cluster + CSS/SVG hills/tartan/skate swirl.
7. **`sofiia` — «Затишна зимова кімната»:** Cashmere latte/soft cream/candle amber/dusty mauve; cozy fairy-light flatlay + arched diary sheet; `Lora` + `Manrope` + `Caveat`; cashmere pocket envelope + amber candle stamp; washi-taped snapshot + tiny playful `100K` star-trophy sticker; AI glowing candle/mug vignette + CSS/SVG bokeh garland/tape/badge.
8. **`padliuntii` — «Нічний драйв · Альпійська траса»:** Midnight asphalt/racing crimson/frosty white/amber glint (playful, not pro-racing); diagonal poster with tachometer `2027` arc; `Unbounded` + `Manrope` + `JetBrains Mono`; carbon-slate folio + crimson stripe + gunmetal seal `П`; rally/lift-pass frame; stylized AI red-car/snowboard alpine graphic + playful CSS/SVG badges/gauges + sparks canvas.
9. **`ulia` — «Цитрусове свято · Теплий феєрверк»:** Rich royal plum `#3b1347` / tangerine `#d9511e` / lemon `#f3c63f` / cream `#fff9ef` / citrus leaf `#467849`; scalloped festive ticket with top citrus-slice banner (`Comfortaa` + `Lora` + `Manrope`); tangerine-flap striped packet envelope + lemon seal `У`; lemon-rimmed arched oval portrait frame (`Зі святом!` ribbon); crisp pure CSS/SVG citrus & confetti art + festive fireworks canvas (`FW=1`).

---

## 5. Non-Negotiable Design & Engineering Requirements

- **Truly unique visual composition per recipient:** Never reuse one shared card layout with swapped colors. Differences must be immediately visible on load.
- **Hybrid illustration approach:** Optimized local AI-generated decorative WebP spot art paired with crisp custom CSS/SVG. Exact per-card asset split lives in the Phase 2 implementation plan and `phase2_concepts.md`.
- **No personal portraits:** Never generate, search, or download real/stock portraits or substitute people for personal photos.
- **Exactly one personal-photo placeholder per card:** Styled uniquely inside each world, mapped to `assets/images/<slug>/portrait.webp` (`object-fit: cover`, configurable `objectPosition`, zero broken `<img>` tags while absent).
- **100% verbatim Ukrainian greeting texts:** Never rewrite, fix typos, shorten, alter punctuation/apostrophes/quotes, or strip emojis inside greetings.
- **Dual URL support:** Preserve both `/<slug>/` (`<slug>/index.html`, `../` prefix) and `/<slug>.html` (`./` prefix) with direct HTTP `200` static HTML and static OG tags (no JS redirects).
- **GitHub Pages compatibility:** No hardcoded `/happy-new-year/` links or root-relative `/assets/` paths in HTML (only inside configured `siteUrl` for absolute `og:image`).
- **Responsive, accessible, reduced-motion safe:** Mobile-first (`320px`, `390px`, `768px`, `1440px`, zero horizontal overflow), `100dvh`, WCAG AA contrast, semantic native buttons, `:focus-visible` outlines, `Escape` close, focus handoff, pause control for continuous ambient motion (omit `aria-pressed` when button text toggles), and full `prefers-reduced-motion: reduce` support (never leave content stuck at `opacity: 0`).
- **Privacy:** `index.html` stays neutral with no recipient list; `<meta>` / OG tags never leak private greeting text.
- **Minimal dependencies:** Pure HTML/CSS/vanilla JS + Python 3 stdlib generator (Pillow only for image optimization/OG generation).

---

## 6. Planned Phase 2 Technical Architecture

Target refactor from Phase 1's shared stylesheet/template into a modular theme architecture:

```text
data/recipients.json          # Adds per-recipient `theme` metadata (template, stylesheet,
                              # fonts, effects, decorations[]) alongside verbatim greeting text
templates/
├── index.html                # Privacy-safe landing cover
├── partials/                 # Shared SEO/head metadata snippet & auto photo/placeholder helper
└── themes/<slug>.html        # 8 distinct semantic HTML structures (envelope, hero, layout, frame)
assets/
├── css/
│   ├── base.css              # Shared resets, focus/a11y helpers, state hooks, ambient-toggle, reduced-motion base
│   └── themes/<slug>.css     # 8 independent visual worlds (layout, palette, fonts, envelope, frame, motion)
├── js/
│   └── core.js               # Shared envelope state machine, focus handoff, Escape, reduced-motion,
│                             # ambient pause toggle, opt-in particle/firework effects
└── images/
    ├── favicon.svg
    ├── og-cover.png
    ├── decorations/<slug>/   # Optimized local WebP decorative spot art (and optional SVG files)
    └── <slug>/portrait.webp  # Future real personal photo target (auto-detected by build.py)
scripts/
├── build.py                  # Reads theme config + partials, generates index.html + 16 card HTML files, verifies verbatim texts
└── optimize_assets.py        # Pillow WebP resizer/compressor (max width, quality, alpha preservation, size budget report)
```

- **Phase 1 migration note:** Keep Phase 1 files (`tokens.css`, `envelope.css`, `card.css`, `card.js`, `templates/card.html`) intact while building Phase 2; migrate all 8 cards and remove superseded Phase 1 files in the cleanup step once all checks pass.
- **Note on landing page:** Keep `index.html` styled cleanly using `base.css` + a tiny `assets/css/landing.css` (or inline critical landing rules) so removing Phase 1 `card.css` never breaks `index.html`.
- **Adding a new recipient:** Add `assets/images/<slug>/`, optional `assets/images/decorations/<slug>/`, `templates/themes/<slug>.html`, `assets/css/themes/<slug>.css`, append entry to `data/recipients.json`, run `python3 scripts/build.py && python3 scripts/build.py --verify`.
- **Replacing a portrait placeholder:** Drop `portrait.webp` (`800–1200 px` wide) into `assets/images/<slug>/`, adjust `photo.objectPosition` (and optionally `aspectRatio`) in `data/recipients.json`, rerun `build.py` + `--verify`.

---

## 7. Remaining Work & Prioritized Checklist

1. ~~**Finalize documentation & approval criteria:**~~ Done.
2. ~~**Generate & optimize Hybrid decorative assets:**~~ Done (`7` WebP assets, `304.9 KB` total; `nika/teapot-cup` cleanly substituted with custom inline SVG + CSS steam after image-model 429 quota error).
3. ~~**Implement modular Phase 2 foundation:**~~ Done (`base.css`, `landing.css`, `core.js`, `templates/partials/`, `build.py` + strict `--verify`).
4. ~~**Build all 9 unique visual worlds:**~~ Done (`nika`, `mother`, `yulia`, `sofiia`, `marta`, `father`, `sister`, `padliuntii`, and restored ninth recipient `ulia`).
5. ~~**Remove superseded Phase 1 files cleanly:**~~ Done after confirming zero dependencies across generated HTML and `build.py`.
6. ~~**Verify all 8 cards visually & functionally locally:**~~ Done (`build.py --verify`, 17-route HTTP subpath check, full 8-card headless Chrome suite + visual screenshot polish pass).
7. **Commit & push to GitHub Pages:** After user approval, commit and push to `main`, then verify live `https://fradid.github.io/happy-new-year/<slug>/`, `.html` routes, decorative WebPs, and Telegram/Viber/WhatsApp OG previews.
8. **Optional future updates:** Drop real portraits into `assets/images/<slug>/portrait.webp`, rebuild/verify, and clarify `«нона»` / `«володька»` if you want extra motifs added later.

---

## Instructions for the Next AI Agent

1. **Read `PROJECT_CONTEXT.md` first**, then `phase2_concepts.md`.
2. **Inspect `git status` / `git log -n 5`** before changing anything so you build accurately from the live state.
3. **Do not repeat the initial project audit** unless a specific file contradicts this document.
4. **Do not incorporate `«нона»` (`nika`) or `«володька»` (`sofiia`) visually** until the user clarifies them separately. Keep both verbatim inside the greeting text.
5. **Never generate or insert personal portraits.** Keep exactly one personal-photo placeholder per card.
6. **Never modify original Ukrainian greeting texts** and never delete `archive/`. Always keep `python3 scripts/build.py --verify` green.
7. **Do not overwrite or delete working Phase 1 files** until Phase 2 replacements are built and verified across `index.html` and all 8 cards.
8. **Complete the approved Phase 2 direction** (8 genuinely distinct visual worlds, Hybrid illustration approach) rather than proposing a new direction from scratch.
9. **Keep solutions lean:** Zero npm packages, zero runtime frameworks, optimized WebP decorative assets, shared `core.js` and `base.css`, and full visual quality across every card.
