# PROJECT_CONTEXT.md

Complete handoff context for continuing `happy-new-year` Phase 2 without repeating the initial audit or losing decisions.

---

## 1. Project Overview

- **Purpose:** A personalized static New Year (`2027`) greeting-cards website for 8 family members and close friends, designed to feel like opening a thoughtfully crafted personal gift via a messenger link rather than visiting a generic web page.
- **Language rules:** All user-facing content (greetings, titles, buttons, labels, placeholders, metadata, landing page) must stay in **Ukrainian**. Code, identifiers, filenames, and technical docs use **English**.
- **Audience & experience:** Primarily opened on mobile phones through messaging apps (Telegram, Viber, WhatsApp, iMessage), plus tablets and desktops. Direct per-recipient links are private; the root landing page must not expose recipient names or link to individual cards.
- **Hosting platform:** GitHub Pages project subpath hosting (`/happy-new-year/`). Remote repository: `https://github.com/Fradid/happy-new-year.git` (branch `main`). Verified live URL: `https://fradid.github.io/happy-new-year/`. Every generated page must work cleanly under `/happy-new-year/` without hardcoded root-relative paths (`/assets/...`).
- **Current stack:** Pure HTML5, CSS3, and vanilla JavaScript (zero npm packages, zero runtime frameworks) plus a Python 3 stdlib generator (`scripts/build.py`; Pillow is used only for generating `assets/images/og-cover.png`).
- **Design evolution:**
  - **Phase 1 (implemented):** Unified Cozy Modern design system (warm ivory `#f6f1e8`, deep forest green `#234236`, burgundy `#6e2c34`, `Cormorant Garamond` + `Manrope`), subtle per-recipient accent tints, accessible 3D envelope, static generator, dual URLs, OG metadata, and placeholders.
  - **Phase 2 (planned, NOT implemented yet):** Redesign every recipient's page into its own distinct visual world (layout, background, palette, typography, envelope, photo frame, decorative art, motion). See Section 4 and `phase2_concepts.md`.

---

## 2. Current Project Status

### Implemented and tested (Phase 1 baseline, commit `3aad8b7`)
- Untouched original 8 HTML files archived in `archive/` (SHA-256 verified identical before and after move).
- Single source of truth created at `data/recipients.json` with verbatim Ukrainian texts extracted programmatically from `archive/*.html`.
- Shared Phase 1 design system built (`assets/css/tokens.css`, `assets/css/envelope.css`, `assets/css/card.css`, `assets/js/card.js`).
- Static generator and verifier built at `scripts/build.py` (auto-detects `assets/images/<slug>/portrait.webp` and switches from placeholder markup to `<img>`).
- All 17 static HTML pages generated: `index.html`, 8 `<slug>.html` files (`./` prefix), and 8 `<slug>/index.html` files (`../` prefix).
- Privacy-safe `index.html` created (zero recipient names or links).
- `assets/images/favicon.svg` and `assets/images/og-cover.png` (1200×630, rendered via Pillow with macOS `PTSerif.ttc` + `Avenir Next.ttc`, verified Cyrillic with no tofu boxes).
- Empty portrait target folders created with `.gitkeep`: `assets/images/<slug>/.gitkeep` for all 8 slugs.
- `README.md` written covering structure, photo replacement, adding/editing recipients, local subpath testing, `siteUrl`, and GitHub Pages deployment.
- **What was actually tested:**
  - `python3 scripts/build.py && python3 scripts/build.py --verify` passed (exit `0`: 17 HTML files, 9 distinct titles, 16/16 card outputs match `archive/` verbatim, all local refs resolve, zero leaks or legacy markup).
  - Local HTTP server test under `http://127.0.0.1:8765/happy-new-year/` returned `200` for all 17 routes and all 6 unique local assets (`0` errors).
  - Headless Chrome (CDP) checks passed (`11/11`, `0` console errors, `0` failed local requests): privacy check on `index.html`, snow toggle (`Вимкнути сніг` ↔ `Увімкнути сніг`), `nika/` open/close/Escape state transitions & focus handoff (`#greeting-title` on open, `[data-open-card]` on close), `father.html` fireworks canvas, `prefers-reduced-motion: reduce`, and zero horizontal overflow at `320×640`, `390×844`, `768×1024`, and `1440×900`.
  - Temporary stub photo test confirmed `build.py` switches both `nika.html` and `nika/index.html` from `.photo-placeholder` to `<img>` and passes `--verify`, then removed and rebuilt cleanly.

- **Verified live GitHub Pages URL:** `https://fradid.github.io/happy-new-year/` returned HTTP `200` on `/`, `/nika/`, `/nika.html`, and `/assets/images/og-cover.png` (`index.html` content length `0xd68` / `3432` bytes matches local build). `siteUrl` in `data/recipients.json` is now set to `"https://fradid.github.io/happy-new-year"` and HTML files rebuilt with absolute `og:image` URLs.
- **What has not been implemented or tested yet:**
  - **Phase 2 unique visual worlds** (`assets/css/base.css`, `assets/css/themes/<slug>.css`, `assets/js/core.js`, bespoke SVG/Hybrid decorative assets, unique layouts/envelopes/photo frames).
  - **Real personal photos:** All 8 cards currently show photo placeholders (`0` photos exist on disk).
  - **Messaging-app crawler preview fetch:** Absolute `og:image` tags are now built locally; verify live Telegram/Viber/WhatsApp previews after pushing the rebuilt HTML.
  - **Cross-browser manual device testing:** Tested in headless Chrome only (not yet verified on real iOS Safari / Android Chrome / Firefox or inside Telegram/Viber in-app browsers).
  - **Git sync status:** Local `main` (`3aad8b7`) is behind `origin/main` by 2 commits (`0e2bb16 Create CNAME`, `9eb3023 Delete CNAME`, so no custom `CNAME` is currently active). `phase2_concepts.md` and `PROJECT_CONTEXT.md` are untracked, and `data/recipients.json` plus the 17 rebuilt HTML files are modified locally.

### Current Project Structure
```text
happy-new-year/
├── PROJECT_CONTEXT.md                # This handoff document
├── phase2_concepts.md                # Full Phase 2 visual worlds proposal
├── README.md                         # Project usage & deployment guide
├── index.html                        # Generated privacy-safe landing cover
├── <slug>.html                       # Generated card pages (./ asset prefix)
├── <slug>/index.html                 # Generated clean-URL aliases (../ asset prefix)
├── archive/                          # Original 8 untouched HTML files (for --verify)
├── data/
│   └── recipients.json               # Single source of truth (year, siteUrl, recipients[])
├── templates/
│   ├── card.html                     # Phase 1 shared HTML template
│   └── index.html                    # Landing page template
├── scripts/
│   └── build.py                      # Zero-dep static generator + --verify checker
└── assets/
    ├── css/
    │   ├── tokens.css                # Phase 1 palette, typography, per-recipient tints
    │   ├── envelope.css              # Phase 1 shared envelope
    │   └── card.css                  # Phase 1 shared card & photo placeholder
    ├── js/
    │   └── card.js                   # Phase 1 state machine, snow toggle, sparkles
    └── images/
        ├── favicon.svg               # Forest-green/gold star favicon
        ├── og-cover.png              # 1200×630 Open Graph preview image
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

### Verbatim Preservation Mechanism
- Each recipient entry in `data/recipients.json` stores `sourceFile` (filename in `archive/`), `heading`, `paragraphs[]`, and `closing`.
- `python3 scripts/build.py --verify` parses the original `archive/<sourceFile>` HTML (`<h1>`, `<p>`, `<p class="big">`) and asserts exact Unicode equality against both `<slug>.html` and `<slug>/index.html`.
- Preserve Ukrainian apostrophe `ʼ` (`U+02BC`), curly quotes `“...”` (`sofiia`) vs guillemets `«...»` (`marta`, `sister`), lowercase style, punctuation, `ахах`, `)`, and emojis including variation selectors (`U+FE0F`) and skin-tone modifier (`🫶🏽` in `yulia`).
- Original `archive/*.html` files also had leftover `<meta name="claude:search">` tags; never reintroduce them.

---

## 4. Phase 2 — Design Concepts (Source: `phase2_concepts.md`)

### Confirmed Decisions
- **All 8 proposed visual worlds are approved** as described in `phase2_concepts.md`. No further design changes are requested before implementation.
- **Hybrid illustration approach confirmed:** Bespoke generated **decorative** spot illustrations (NOT personal portraits) for `nika`, `yulia`, `mother`, and `sofiia`; crisp custom SVG/CSS worlds for `marta`, `father`, `sister`, and `padliuntii`.
- **Confirmed recipient details:**
  - **Ніка (`nika`):** `нона` refers to a cat. Cat-related decorative elements are appropriate.
  - **Тато (`father`):** No additional hobbies or personal interests to include. Keep the Midnight Brass Gala concept (Art Deco and fireworks).
  - **Софійка (`sofiia`):** `володька` refers to Sofiia's brothers. Preserve the original greeting verbatim; do not invent additional details or motifs about them.
  - **Падлюнтій (`padliuntii`):** Cars, mountains, and snowboarding are all acceptable themes. Keep the existing concept unchanged.
- Keep all 8 existing English slugs, dual URL formats (`/slug/` and `/slug.html`), privacy-safe `index.html`, verbatim Ukrainian texts, GitHub Pages compatibility, accessibility, reduced motion, and exactly one personal-photo placeholder per card.
- Original 8 HTML files stay untouched in `archive/`.
- Keep `fireworks: true` spirit on `father` and `padliuntii` (upgraded, restrained celebratory style).
- Live GitHub Pages base URL verified as `https://fradid.github.io/happy-new-year` (no custom `CNAME` active).

### Unresolved Questions
None. All Phase 2 concepts and recipient clarifications are confirmed and ready for implementation.

### Visual Identity Summary for All 8 Recipients

1. **`nika` — «Затишна чайна кімната»** (Cozy tea room & vintage thrift boutique)
   - *Greeting cues:* Tea ceremonies, thrift-shop finds, cats (`киця`), `нона` (confirmed: a cat — cat-related decorative elements are appropriate), warm smile. (Archive: dog, cat, teacup.)
   - *Palette:* Matcha cream `#f2ede2`, terracotta `#b55d42`, roasted oolong `#4e3528`, steamed milk `#fffaf3`, sage accent.
   - *Background & layout:* Sunlit window light shafts on textured paper; asymmetric desktop scrapbook (letter + tilted side card), cozy mobile stack.
   - *Typography:* `Cormorant Garamond` + `Manrope` + `Caveat` (tiny captions only).
   - *Envelope & photo frame:* Craft-paper origami tea-pouch with terracotta ribbon band; taped Polaroid with tea-leaf corner.
   - *Art & motion (Hybrid — generated spot art):* Steaming ceramic teapot/cup, curled-up cat, pressed tea leaves, vintage clothing-tag nod; gentle rising steam + sunlit dust motes.

2. **`marta` — «Зоряна листівка з подорожі»** (Celestial twilight travel postcard)
   - *Greeting cues:* Shining star/smile, English study & creative growth, moving abroad, travel, great shots, parents + cat & dog. (Archive: cat, dog, star.)
   - *Palette:* Twilight indigo-violet `#1d1f3a` → `#34325c`, moonlight ivory `#f8f4ec`, lavender mist `#a9a3db`, champagne star-gold `#e6c67c`.
   - *Background & layout:* Deep starry twilight sky + clouds; horizontal airmail postcard opening into split gallery.
   - *Typography:* `Playfair Display` + `Onest` + `IBM Plex Mono` (stamp/coordinate numerals).
   - *Envelope & photo frame:* Midnight airmail envelope with foil border & glowing star seal; 35mm film-strip frame with viewfinder ticks.
   - *Art & motion (SVG/CSS):* Constellation linework, crescent moon, `AIR MAIL · 2027` postage stamp, tiny horizon cat & dog silhouettes; calm star twinkling + drifting clouds.

3. **`mother` — «Гірська листівка з Чорногорії · 4000 м»** (Montenegro & alpine travel poster)
   - *Greeting cues:* Building a sense of home after moving, trips she organized, climbing a 4000 m peak, independent Montenegro travel. (Archive: airplane, mountain, blossom.)
   - *Palette:* Adriatic alpine teal `#cfe3ea` → `#8bb0b8`, pine shadow `#244348`, limestone cream `#fcf9f2`, sunrise apricot `#d99c72`.
   - *Background & layout:* Full-bleed layered karst mountain hero leading into clean expedition-journal reading column.
   - *Typography:* `Lora` + `Manrope`.
   - *Envelope & photo frame:* Alpine travel-folio with contour-map lining & brass peak/compass seal; mounted vintage scenic postcard with `4000 m` stamp.
   - *Art & motion (Hybrid — generated spot art):* Karst peaks illustration, topographic contour lines, gliding paper-plane arc, mountain wildflower; slow valley mist + gentle scroll parallax.

4. **`father` — «Нічний новорічний салют»** (Midnight brass gala invitation)
   - *Greeting cues:* Confidence, living in the present, horse-strong health, prosperity, best year ahead. Original `FW=1`. (Confirmed: no additional hobbies or interests; keep Midnight Brass Gala concept with Art Deco and fireworks.)
   - *Palette:* Deep midnight navy `#101526` → `#182138`, brushed brass gold `#d4af64`, champagne ivory `#f6f0e2`.
   - *Background & layout:* Architectural dark starry canvas with restrained Art-Deco glow; bold compact poster framing shorter greeting so it feels monumental.
   - *Typography:* `Cormorant Garamond` + `Manrope`.
   - *Envelope & photo frame:* Matte navy tuxedo-fold envelope with embossed gold crest seal `Т`; double-brass corner gallery portrait frame.
   - *Art & motion (SVG/CSS):* Oversized `2027` Art-Deco crest, fine sunburst rays, upgraded champagne-gold firework arcs; dignified firework bursts + subtle metallic seal sheen.

5. **`sister` — «Б'юті-едіторіал / Глянцевий журнал»** (Modern Parisian fashion & beauty editorial)
   - *Greeting cues:* Mistakes as ingredient of success, summer/winter trips together, calm/nerves, dream job, glowing light makeup, photos & money. (Archive: lipstick, dress, handbag.)
   - *Palette:* Luminous silk blush `#f4e5e6` → `#eed8da`, alabaster `#fffdfc`, espresso-plum `#3b1e29`, rose-gold `#b66e72`, berry `#8c3952`.
   - *Background & layout:* Soft pearl-silk gradient + fine editorial gridlines; asymmetric magazine spread with masthead (`2027 · SPECIAL EDITION`).
   - *Typography:* `Playfair Display` italic + `Inter` (or `Manrope`).
   - *Envelope & photo frame:* Blush silk-ribbon letterfold with slim berry-rose belly band & pearl-rimmed seal; clean editorial portrait frame with shoot crop ticks.
   - *Art & motion (SVG/CSS):* Minimalist ribbon & light-sparkle line art (no loud polka dots); pearlescent glints + graceful band slide reveal.

6. **`yulia` — «Шотландські пагорби та казкова ферма»** (Whimsical Scottish Highlands meadow)
   - *Greeting cues:* World travel, Scotland farm (`корівок, капібар, конячок, морських свинок`), radiant makeup, skating backwards/tricks, skiing/snowboarding. (Archive: cow, horse, hamster.)
   - *Palette:* Highland moss sage `#dce8d3` → `#b6ccb0`, tartan pine `#2e462c`, oat cream `#fcfaf1`, buttercup gold `#d4a64a`, dusty rose `#c98c84`.
   - *Background & layout:* Rolling misty Scottish hills + subtle translucent tartan ribbon trim; storybook postcard wrapping rounded cream journal sheet.
   - *Typography:* `Lora` + `Comfortaa` accents + `Manrope` (note: do not use `Fraunces` — lacks Cyrillic).
   - *Envelope & photo frame:* Botanical sage garden envelope with tartan trim & pine/clover seal; wooden-pinned polaroid with clover/hill accent.
   - *Art & motion (Hybrid — generated spot art):* Highland cow & capybara vignette, ice-skate swirl divider, snow-dusted ski ridge nod; swaying mist, sparkles, spring bounce reveal.

7. **`sofiia` — «Затишна зимова кімната»** (Cozy hygge room & fairy-light scrapbook)
   - *Greeting cues:* Glow-up/self-care, overcoming anxiety, good relationships, `100к в бравлі`, `володька` (confirmed: Sofiia's brothers — preserve greeting verbatim without inventing additional details), photos/videos, money, great outfits. (Archive: candle, teddy bear, coffee cup.)
   - *Palette:* Cashmere latte `#eadfd5` → `#dfd0c3`, toasted cocoa `#42332d`, candlelight amber `#d69854`, dusty mauve `#a86f6b`, soft cream `#fffcf7`.
   - *Background & layout:* Warm candle-glow & fairy-light bokeh ambience; layered desk flatlay with soft arched cream diary sheet.
   - *Typography:* `Lora` + `Manrope` + `Caveat` sticker notes.
   - *Envelope & photo frame:* Cashmere pocket diary envelope with warm amber candle stamp; washi-taped snapshot with golden `100K` star-trophy sticker nod.
   - *Art & motion (Hybrid — generated spot art):* Illustrated glowing candle & cozy cup/corner vignette, fairy-light garland; soft slow bokeh breathing (WCAG safe, never flashing).

8. **`padliuntii` — «Нічний драйв · Альпійська траса»** (Midnight motorsport & alpine night drive)
   - *Greeting cues:* Playful banter (`дурний падлюнтій`, `лільтус`), cheap fuel, beating a BMW driver (`вставити бмвісту`), money, big bright moments. Original `FW=1`. (Archive: snowboarder, red car, mountain — confirmed: cars, mountains, and snowboarding are all acceptable themes.)
   - *Palette:* Midnight asphalt `#0c1624` → `#17263b`, racing crimson `#d1323d`, brushed aluminum `#99aab9`, frosty white `#f2f5f9`, amber glint `#e3a948`.
   - *Background & layout:* Dark night road/mountain horizon + atmospheric light streaks; sleek diagonal motorsport poster with tachometer `2027` arc.
   - *Typography:* `Unbounded` or `Montserrat` + `Manrope` + `JetBrains Mono` (all Cyrillic-capable).
   - *Envelope & photo frame:* Matte carbon-slate folio with diagonal crimson racing stripe & gunmetal seal `П`; motorsport pit-pass / rally badge frame.
   - *Art & motion (SVG/CSS):* Tachometer arc, racing stripe, mini fuel-drop / checkered-flag micro-badge, night ridge silhouette, upgraded crimson-and-gold firework sparks; crisp precision slide reveal.

---

## 5. Non-Negotiable Design & Engineering Requirements

- **Truly unique visual composition per recipient:** Never reuse one shared card layout with swapped colors. Differences must be immediately visible on load.
- **Hybrid illustration approach:** Generated decorative assets only for `nika`, `yulia`, `mother`, `sofiia`; custom SVG/CSS for `marta`, `father`, `sister`, `padliuntii`. Optimize generated rasters to local WebP/PNG.
- **No personal portraits:** Never generate, search, or download real/stock portraits or decorative people photos.
- **Exactly one personal-photo placeholder per card:** Styled uniquely inside each world, ready for future `assets/images/<slug>/portrait.webp` drop-in (`object-fit: cover`, configurable `objectPosition`, zero broken `<img>` tags while absent).
- **100% verbatim Ukrainian greeting texts:** Never rewrite, fix typos, shorten, alter punctuation/apostrophes/quotes, or strip emojis inside greetings.
- **Dual URL support:** Preserve both `/<slug>/` (`<slug>/index.html`, `../` prefix) and `/<slug>.html` (`./` prefix) with direct HTTP 200 static HTML and static OG tags (no JS redirects).
- **GitHub Pages compatibility:** No hardcoded `/happy-new-year/` or root-relative `/assets/` paths in HTML.
- **Responsive, accessible, reduced-motion safe:** Mobile-first (`320px`, `390px`, `768px`, `1440px`, zero horizontal overflow), `100dvh`, WCAG AA contrast, semantic native buttons, `:focus-visible` outlines, `Escape` close, focus handoff, pause control for continuous ambient motion (omit `aria-pressed` when button text toggles), and full `prefers-reduced-motion: reduce` support (never leave content stuck at `opacity: 0`).
- **Privacy:** `index.html` stays neutral with no recipient list; `<meta>` / OG tags never leak private greeting text.
- **Minimal dependencies:** Pure HTML/CSS/vanilla JS + Python 3 stdlib generator.

---

## 6. Planned Phase 2 Technical Architecture

Target refactor from Phase 1's shared stylesheet/template into a modular theme architecture:

```text
data/recipients.json          # Adds per-recipient `theme` config (layout, envelopeVariant,
                              # photoFrame, motion, fonts, decorativeAssets) alongside verbatim text
templates/
├── index.html                # Privacy-safe landing cover
└── themes/<slug>.html        # (or section partials) distinct envelope + hero + layout + photo-frame markup
assets/
├── css/
│   ├── base.css              # Shared resets, focus/a11y helpers, state hooks, snow/reduced-motion base
│   └── themes/<slug>.css     # 8 independent visual worlds (layout, palette, fonts, envelope, frame, motion)
├── js/
│   └── core.js               # Shared envelope state machine, focus handoff, Escape, reduced-motion, optional effects
└── images/
    ├── favicon.svg
    ├── og-cover.png
    ├── decorations/<slug>/   # Bespoke decorative WebP/PNG/SVG assets for hybrid cards (nika, yulia, mother, sofiia)
    └── <slug>/portrait.webp  # Future real personal photo target (auto-detected by build.py)
scripts/build.py              # Reads theme config + partials, generates index.html + 16 card HTML files, verifies verbatim texts
```

- **Note on Phase 1 migration:** Keep `assets/css/tokens.css`, `envelope.css`, `card.css`, and `assets/js/card.js` intact until Phase 2 equivalents are built and verified, then remove superseded files cleanly in the same wave.
- **Adding a new recipient:** Create `assets/images/<slug>/` (plus optional `assets/images/decorations/<slug>/`), add `assets/css/themes/<slug>.css` (and markup partial if custom), append entry to `data/recipients.json`, run `python3 scripts/build.py && python3 scripts/build.py --verify`.
- **Replacing a portrait placeholder:** Drop `portrait.webp` (`800–1200 px` wide) into `assets/images/<slug>/`, adjust `photo.objectPosition` (and optionally `aspectRatio`) in `data/recipients.json`, rerun `build.py` + `--verify`.

---

## 7. Remaining Work & Prioritized Checklist

1. ~~**Finish confirming Phase 2 concepts:**~~ Done — all 8 visual worlds, Hybrid illustration approach, and recipient clarifications are approved and recorded.
2. **Create and optimize decorative assets:** Generate bespoke decorative (non-portrait) spot art for `nika`, `yulia`, `mother`, `sofiia` into `assets/images/decorations/<slug>/` and craft clean custom SVGs for `marta`, `father`, `sister`, `padliuntii`.
3. **Implement modular Phase 2 architecture:** Refactor into `assets/css/base.css`, `assets/js/core.js`, theme markup templates/partials, and `scripts/build.py` theme rendering while keeping `--verify` strict.
4. **Build all 8 unique visual worlds:** Implement `assets/css/themes/<slug>.css` one card at a time with distinct layouts, backgrounds, Google Font pairings (Ukrainian Cyrillic verified!), envelopes, photo frames, and motion signatures.
5. **Preserve all original greeting texts:** Confirm `python3 scripts/build.py --verify` passes `16/16` verbatim checks against `archive/` after every batch.
6. **Verify all 8 cards visually and functionally:** Run headless/live browser checks across all 8 recipients (closed envelope + open card + photo placeholder + close/Escape + focus + reduced motion + overflow at `320px`, `390px`, `768px`, `1440px` + `0` console/network errors). Inspect screenshots for every single card so none look generic or alike.
7. **Verify live GitHub Pages deployment & previews:** After pushing Phase 2, re-verify `/happy-new-year/<slug>/`, `/happy-new-year/<slug>.html`, and live Open Graph previews (`siteUrl` is already set to `https://fradid.github.io/happy-new-year`).
8. **Update `README.md`:** Document the new Phase 2 theme architecture (`base.css`, `themes/<slug>.css`, `core.js`, `decorations/`), asset replacement, and final deployment steps.

---

## Instructions for the Next AI Agent

1. **Read `PROJECT_CONTEXT.md` first**, then read `phase2_concepts.md` in the project root.
2. **Inspect the current working tree and `git status` / `git log -n 5`** before changing anything so you build accurately from the live state.
3. **Do not repeat the initial project audit** unless a specific file contradicts this document.
4. **Do not overwrite or delete working Phase 1 files** without replacing and verifying them cleanly.
5. **Proceed directly with the approved Phase 2 concepts:** All 8 visual worlds, the Hybrid illustration approach, and all recipient clarifications are finalized (no need to re-ask).
6. **Never modify original Ukrainian greeting texts** and never delete `archive/`. Always keep `python3 scripts/build.py --verify` green.
7. **Never generate or insert personal portraits.** Keep exactly one personal-photo placeholder per card.
8. **Complete the approved Phase 2 direction** (8 distinct visual worlds, Hybrid illustration approach) rather than proposing a brand-new direction from scratch.
9. **Keep solutions lean:** No npm frameworks, no unnecessary libraries, no redundant audits or wasted turns/credits. Reuse `scripts/build.py`, `core.js`, and `base.css`, and put creative effort into making each card genuinely unforgettable.
