# Redesign Phase 2 — Final Approved Visual Worlds

Every card keeps its **exact original Ukrainian greeting text**, existing URLs (`<slug>/` and `<slug>.html`), GitHub Pages compatibility under `/happy-new-year/`, accessibility (`prefers-reduced-motion`, keyboard focus, WCAG AA contrast), and **exactly one dedicated personal-photo placeholder**.

**Core principle:** No shared visual layout. Each of the 8 cards is an individually designed visual world with its own composition, background atmosphere, typography pairing, envelope design, photo-frame treatment, motion signature, and Hybrid decorative art set (custom AI-generated decorative illustrations combined with CSS/SVG).

> **Strict rule for AI-generated assets:** Decorative illustrations only. Never generate AI personal portraits, substitute people for the recipient's personal photograph, or search/download personal photos.

---

## Visual Worlds Overview

| Recipient | World / Mood | Background | Layout Style | Typography (Cyrillic) | Photo Frame | Envelope | Hybrid Art Strategy |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Ніка** (`nika`) | Cozy tea room & vintage thrift boutique | Sunlit matcha cream & diagonal window light shafts | Asymmetric scrapbook (letter + tilted polaroid side card on desktop) | `Cormorant Garamond` + `Manrope` + `Caveat` captions | Taped Polaroid with tea-leaf corner | Origami craft tea-pouch with terracotta ribbon | AI spot art (`sleeping-cat.webp`) + custom SVG teapot & steam + CSS/SVG (sunbeams, paper tag, tape, tea divider) |
| **Марта** (`marta`) | Celestial twilight travel postcard | Deep indigo-violet starry sky & soft clouds | Horizontal airmail postcard opening into split twilight gallery | `Playfair Display` + `Onest` + `IBM Plex Mono` | 35mm film-strip frame with viewfinder ticks | Midnight airmail envelope with foil border & star seal | CSS/SVG (constellations, crescent moon, airmail stamp, film ticks, pet silhouettes) |
| **Мама** (`mother`) | Warm Montenegro & 4000 m alpine travel poster | Bright Adriatic morning teal, sunlit mist & apricot glow | Full-bleed illustrated mountain panorama + airy expedition journal | `Lora` + `Manrope` | Mounted vintage scenic postcard (`4000 m` stamp) | Alpine travel-folio with contour-map lining & brass seal | AI scenic spot art (karst peaks panorama + alpine blossom) + CSS/SVG (contours, paper-plane arc, altitude stamp) |
| **Тато** (`father`) | Midnight navy & brass gala invitation | Deep midnight navy & geometric Art Deco light | Monumental compact gala poster framing shorter wish | `Cormorant Garamond` + `Manrope` | Double-brass corner gallery portrait frame | Matte navy tuxedo-fold envelope with embossed brass crest | CSS/SVG (Art Deco `2027` crest, sunburst lines, borders) + canvas gold fireworks |
| **Сестричка** (`sister`) | Festive Parisian fashion editorial (personal celebration) | Luminous pearl-blush silk & fine celebratory light | Asymmetric personal-edition spread with festive masthead | `Playfair Display` italic + `Manrope` | Editorial portrait mat with soft crop marks & sparkle | Blush silk-ribbon letterfold with berry belly band & pearl seal | CSS/SVG (ribbon art, gridlines, festive stars, crop marks) |
| **Юля** (`yulia`) | Scottish Highlands meadow & fairy farm | Misty sage watercolor hills & faint tartan accent | Storybook watercolor postcard wrapping rounded oat-cream sheet | `Lora` + `Comfortaa` accents + `Manrope` | Wooden-pinned polaroid with clover & hill border | Botanical sage garden envelope with tartan trim & clover seal | AI watercolor spot art (Highland hills + cow & capybara vignette) + CSS/SVG (tartan ribbon, skate swirl, ski ridge) |
| **Софійка** (`sofiia`) | Cozy hygge room & fairy-light scrapbook | Warm latte cashmere & glowing amber bokeh | Layered desk flatlay with fairy-light garland & arched diary sheet | `Lora` + `Manrope` + `Caveat` micro-notes | Washi-taped snapshot + tiny playful `100K` star-trophy sticker | Cashmere pocket letter with warm amber candle stamp | AI cozy spot art (candle + ceramic mug vignette) + CSS/SVG (bokeh garland, washi tape, mini `100K` badge) |
| **Падлюнтій** (`padliuntii`) | Playful midnight motorsport & alpine night drive | Deep asphalt navy, alpine ridge & playful light streaks | Cheeky diagonal poster with tachometer `2027` arc | `Unbounded` + `Manrope` + `JetBrains Mono` | Playful pit-pass / rally badge frame | Carbon-slate folio with crimson stripe & gunmetal seal `П` | AI spot art (`alpine-car-spot.webp`) + CSS/SVG + canvas sparks |
| **Уля** (`ulia`) | Plum & citrus celebration ticket (godmother) | Rich warm plum with subtle sunlit citrus & confetti flecks | Scalloped festive ticket with top citrus-slice banner | `Comfortaa` + `Lora` + `Manrope` | Lemon-rimmed arched portrait frame (`Зі святом!` ribbon) | Striped citrus packet with tangerine flap & lemon seal `У` | Pure CSS/SVG (citrus slices, scalloped borders, confetti) + fireworks canvas |

---

## Detailed Approved Concepts (All 8 Recipients)

### 1. Ніка (`nika`) — «Затишна чайна кімната»

- **Art direction:** Warm, unhurried tea room meets cozy vintage thrift boutique — tactile paper, sunlight through a window, gentle humor, and feline calm. Grounded in greeting cues (`вайбових чайних церемоній`, `класних шмоток в секонді`, `як в котиків`, `киця`) and archive stickers (cat, dog, teacup).
- **Deferred detail:** Do **not** build visual motifs or assumptions around the ambiguous reference to `«нона»` yet — it will be clarified separately by the user. Preserve the original greeting text verbatim. Cat-inspired motifs remain grounded directly in `як в котиків` and `киця`.
- **Composition & layout:** Asymmetric desktop scrapbook: the tea-stained cream letter column sits slightly left-of-center while the tilted taped Polaroid photo frame and a small vintage clothing-tag margin note rest beside it; stacks naturally into a cozy vertical flow on mobile.
- **Color palette:** Matcha cream `#f2ede2`, steamed milk `#fffaf3`, terracotta `#b55d42`, roasted oolong brown `#4e3528`, muted tea-leaf sage `#6b7a5e`, soft sepia ink `#3a2a21`.
- **Typography:** `Cormorant Garamond` (display headings & envelope label), `Manrope` (readable body), `Caveat` (small handwritten Polaroid/tag accents only).
- **Decorative illustrations (Hybrid — implemented):**
  - *AI-generated decorative WebP:* `sleeping-cat.webp` (`265×151`, `10.5 KB` transparent RGBA) — cozy curled-up ginger tabby cat matching the terracotta-and-cream palette.
  - *CSS/SVG:* Custom terracotta ceramic teapot & steaming teacup inline SVG with gentle rising CSS steam wisps *(substituted cleanly for `teapot-cup.webp` after the image generator returned a 429 quota error)*, diagonal sunlit window light shafts, subtle paper grain gradient, tiny vintage clothing-tag note, masking-tape strips, tea-leaf hairline divider.
- **Envelope design:** Origami craft-paper tea-pouch envelope with folded side seams, terracotta belly ribbon, and stamped circular seal `Н`.
- **Personal photo-frame treatment:** Slightly tilted (`-1.5deg` on desktop, upright on small mobile) Polaroid frame held by translucent cream paper tape, with a tiny pressed tea-leaf sprig tucked at the lower corner. Placeholder reads `Місце для особистого фото`.
- **Motion direction:** Unhurried, cozy pacing — gentle rising steam wisps (CSS/SVG), slow drifting sunlit dust specks, smooth ribbon slip & paper unfold. Fully static under `prefers-reduced-motion`.

---

### 2. Марта (`marta`) — «Зоряна листівка з подорожі»

- **Art direction:** Dreamy, hopeful celestial twilight travel postcard capturing growth, creativity, learning, future moves abroad, and favorite snapshots. Grounded in `справжня зірочка`, `осліплюючою посмішкою`, `вивчення англійської`, `прогресування у творчості`, `переїздом в іншу країну`, `файних кадрів і подорожей`, and `котика з собачкою` (plus archive cat, dog, star stickers).
- **Composition & layout:** Opens from a horizontal midnight airmail postcard into a balanced split twilight gallery: luminous ivory letter panel paired with a 35mm-framed photo placeholder beside a starlit celestial header; single airy column on mobile.
- **Color palette:** Deep twilight indigo `#1b1f3b` → muted violet `#35325e`, moonlight ivory `#f8f4ec`, soft lavender mist `#a9a3db`, champagne star-gold `#e6c67c`, crisp slate-indigo ink `#242640` on the letter panel.
- **Typography:** `Playfair Display` (headings & star-postcard title), `Onest` (clean modern body with Ukrainian support), `IBM Plex Mono` (airmail stamp, date, and camera-viewfinder numerals).
- **Decorative illustrations (Hybrid — CSS/SVG primary + subtle generated sky texture optional):**
  - *CSS/SVG:* Constellation lines linking glowing stars, slender crescent moon, `AIR MAIL · 2027` postage stamp with perforated edge and wavy postmark, tiny cat & dog silhouettes perched on the distant horizon line, 35mm camera viewfinder ticks & corner brackets.
  - *Optional AI-generated accent:* None required — crisp layered vector constellations and CSS atmospheric gradients keep the twilight sky sharp at every DPR and lightweight on mobile.
- **Envelope design:** Midnight-blue airmail envelope with classic alternating champagne/lavender edge stripes, subtle foil border, and a glowing gold star seal `М`.
- **Personal photo-frame treatment:** Horizontal/vertical-adaptable `4 / 5` 35mm film-strip / camera-viewfinder frame with subtle sprocket edge ticks, corner focus brackets, and crisp mono index label (`FRAME 27`). Placeholder reads `Місце для особистого фото`.
- **Motion direction:** Calm twinkling stars (slow staggered opacity), subtle drifting cloud glow, shimmering unseal before the postcard glides up. Static fallback for `prefers-reduced-motion`.

---

### 3. Мама (`mother`) — «Гірська листівка з Чорногорії · 4000 м»

- **Art direction:** **Warm, uplifting, adventurous, and emotionally positive** alpine travel poster celebrating freedom, gratitude, family warmth, and shared memories. Explicitly avoids any dark, cold, or overly serious mood. Grounded in `відчуття дому`, `поїздки, які ти організовувала`, `лізти в гори, хоча б на якийсь 4тисячник`, and `самостійних подорожей, як в Чорногорію` (plus archive mountain, airplane, blossom stickers).
- **Composition & layout:** Full-bleed bright illustrated morning mountain panorama crowning a spacious, sunlit limestone-cream expedition journal sheet. Photo frame sits like a treasured mounted postcard beneath or alongside the story with warm sunrise accents and airy margins.
- **Color palette:** Morning Adriatic sky `#d8ebf0` → `#a8cdd4`, sunlit limestone cream `#fcf9f2`, warm sunrise apricot `#d99c72`, soft alpine meadow `#7f9f8e`, pine-teal ink `#244348` (high-contrast reading ink, never gloomy dark blocks).
- **Typography:** `Lora` (warm editorial serif headings & closing), `Manrope` (clean, approachable body text).
- **Decorative illustrations (Hybrid):**
  - *AI-generated decorative WebP:* (1) Bright, warm sunlit watercolor/gouache panorama of Montenegrin karst mountains meeting hazy morning valley light with apricot sunrise highlights; (2) Delicate small alpine blossom / edelweiss spot cluster for the journal margin/footer.
  - *CSS/SVG:* Faint topographic contour lines watermarked on the cream paper, tiny dashed flight-arc with gliding paper airplane icon, crisp circular `4000 m · 2027` altitude stamp, subtle compass rose mark.
- **Envelope design:** Warm linen alpine travel-folio envelope with subtle topographic contour-map flap lining, sky-teal inner band, and an antique-brass mountain-peak/compass seal `М`.
- **Personal photo-frame treatment:** Mounted vintage scenic postcard with scalloped/double-lined cream border, slight warm shadow, tiny corner photo mounts, and the tilted `4000 m` ink postmark stamp overlapping the frame corner. Placeholder reads `Місце для особистого фото`.
- **Motion direction:** Bright and breezy — slow drifting sunlit valley mist layers, gentle subtle parallax on the mountain header where supported, soft paper-folio unfolding. Respects `prefers-reduced-motion`.

---

### 4. Тато (`father`) — «Нічний новорічний салют»

- **Art direction:** Dignified, confident, celebratory Midnight Navy & Brass Gala invitation. Composed intentionally to frame a shorter, punchier greeting so it feels monumental and warm rather than sparse. Grounded in `впевненішим`, `тільки сьогоднішній день`, `кінського здоровʼя`, `побільше грошей`, and the original `FW=1` fireworks flag. No invented hobbies or personal interests.
- **Composition & layout:** Monumental symmetrical gala poster with generous negative space: an Art Deco stepped arch frame enclosing the oversized `2027` crest, concise greeting block in strong centered hierarchy, double-brass portrait frame, and celebratory closing bar.
- **Color palette:** Midnight navy `#101526` → `#18233c`, brushed brass gold `#d4af64`, warm champagne ivory `#f6f0e2`, muted antique bronze `#9e7e3e`, soft slate border `rgba(212, 175, 100, 0.35)`.
- **Typography:** `Cormorant Garamond` (bold stately headings, numerals, and closing), `Manrope` (crisp readable body with high contrast `#f6f0e2` on `#101526` / `#141c30`).
- **Decorative illustrations (Hybrid — crisp SVG/CSS + canvas fireworks):**
  - *CSS/SVG:* Stepped Art Deco double border frame, oversized `2027` geometric crest, radiating fine gold sunburst lines, symmetrical diamond dividers, corner brass brackets.
  - *Canvas effect:* Restrained, crisp champagne-gold and warm-ivory firework bursts (upgraded from original `FW=1`, short 3-second gentle sequence on open, zero neon or rapid flashing).
- **Envelope design:** Matte midnight-navy tuxedo-fold envelope with angled lapel lines, fine brass pin-stripe trim, and an embossed brushed-brass crest seal `Т`.
- **Personal photo-frame treatment:** Gallery-style double-brass corner-bracket frame resting over a subtle dark velvet mat, centered cleanly inside the Art Deco arch. Placeholder reads `Місце для особистого фото`.
- **Motion direction:** Measured and stately — crisp envelope fold release, faint metallic shimmer sweep across the brass crest, dignified champagne-gold firework arcs on open. Static under `prefers-reduced-motion`.

---

### 5. Сестричка (`sister`) — «Б'юті-едіторіал / Глянцевий журнал»

- **Art direction:** **Festive, personal New Year celebration styled like a chic Parisian editorial spread** — warm, sisterly, luminous, and celebratory, explicitly **NOT** resembling a commercial cosmetics store, ad banner, or fashion brand website. Grounded in `помилки - це інгредієнт успіху`, shared summer/winter travels, `берегти свої нерви`, dream job, `як сяє твій легкий макіяж`, `подорожей, фоточок та грошей` (plus archive lipstick, dress, handbag spirit translated into refined minimalism).
- **Composition & layout:** Asymmetric personal magazine spread with a festive Ukrainian masthead (`ОСОБИСТИЙ ВИПУСК · 2027` — warm and personal, zero fake brand names/prices/barcodes!), generous alabaster paper margins, delicate vertical editorial rule, body column paired offset with the portrait frame on desktop, graceful stacked editorial on mobile.
- **Color palette:** Luminous blush-pearl silk `#f5e7e8` → `#edd8db`, crisp alabaster `#fffdfc`, espresso-plum ink `#3b1e29`, rose-gold `#b66e72`, festive berry accent `#8c3952`, soft champagne star glint `#d9b58d`.
- **Typography:** `Playfair Display` (italic display headlines & festive closing), `Manrope` (clean modern body & delicate tracked issue line).
- **Decorative illustrations (Hybrid — crisp SVG/CSS):**
  - *CSS/SVG:* Luminous silk-gradient backdrop with subtle pearl sheen, hairline editorial column guides, delicate festive four-point New Year star sparkles, minimalist flowing silk-ribbon contour line, editorial photo crop marks. Replaces the old bright pink polka dots completely.
  - *Brand safety:* No lipstick/perfume ads, no SKU/barcode clichés, no commercial callouts. Keeps the celebratory holiday warmth front and center.
- **Envelope design:** Boutique blush letterfold envelope wrapped in a slim berry-rose silk belly band with a pearl-rimmed circular monogram seal `С`.
- **Personal photo-frame treatment:** Refined editorial portrait frame on an alabaster mat with fine rose-gold corner crop ticks and a tiny festive champagne-gold star accent beside the frame. Placeholder reads `Місце для особистого фото`.
- **Motion direction:** Graceful and airy — silky ribbon slide-off on open, delicate pearlescent sparkle glints (slow opacity drift), smooth editorial reveal. Static under `prefers-reduced-motion`.

---

### 6. Юля (`yulia`) — «Шотландські пагорби та казкова ферма»

- **Art direction:** Whimsical, heartwarming watercolor storybook world blending misty Scottish Highlands dreams with playful winter-sports sparkle. Grounded in `Шотландію, купити собі ферму` (`корівок, капібар, конячок, морських свинок`), world travel, `сяючий... макіяж⭐️`, `кататися на ковзанах задом`, and `лижах чи там сноуборді` (plus archive cow, horse, hamster stickers).
- **Composition & layout:** Illustrated rolling Highland hills frame the viewport; the rounded oat-cream storybook sheet sits gently nestled inside the meadow with a charming animal vignette at the top edge, wooden-pinned polaroid photo frame tucked asymmetrically, and an ice-skate swirl divider leading to the closing wish.
- **Color palette:** Highland moss sage `#dce8d3` → `#b6ccb0`, oat cream `#fcfaf1`, deep tartan pine `#2e462c`, buttercup gold `#d4a64a`, soft dusty rose `#c98c84`, misty sky `#e8f0e6`.
- **Typography:** `Lora` (warm storybook serif headings), `Comfortaa` (light playful badge/year accents), `Manrope` (clear readable body). (Never use `Fraunces` — lacks Cyrillic.)
- **Decorative illustrations (Hybrid):**
  - *AI-generated decorative WebP:* (1) Charming watercolor storybook vignette of a fluffy Scottish Highland cow and a calm capybara resting on mossy sage hills with soft distant snow-dusted peaks (no people!); (2) Small matching watercolor wildflower/clover + tiny wooden signpost accent cluster.
  - *CSS/SVG:* Layered translucent misty hill silhouettes across bottom/edges, subtle low-opacity tartan ribbon strip border, graceful figure-skating swirl loop divider, tiny sparkling makeup-star flecks, wooden clothespin/button pin graphic.
- **Envelope design:** Botanical sage garden envelope with subtle translucent tartan trim along the flap seam and a deep-pine embossed clover/monogram seal `Ю`.
- **Personal photo-frame treatment:** Cozy rounded-corner oat-cream polaroid pinned visually by a minimalist wooden clothespin/button graphic, bordered by delicate clover & tiny hill sprigs. Placeholder reads `Місце для особистого фото`.
- **Motion direction:** Gentle storybook charm — soft swaying mist wisps, twinkling golden flecks, subtle cheerful spring bounce when the card opens. Static under `prefers-reduced-motion`.

---

### 7. Софійка (`sofiia`) — «Затишна зимова кімната»

- **Art direction:** Soft, comforting hygge bedroom & fairy-light scrapbook celebrating self-care, calm confidence, warm memories, and playful little wins. Grounded in glow-up/self-care, overcoming anxiety, good relationships, `100к в бравлі`, and `фоточок/відео, грошей і файних шмоток` (plus archive candle, teddy bear, coffee cup stickers).
- **Deferred detail:** Do **not** incorporate the ambiguous reference to `«володька»` yet — it will be clarified separately by the user. Preserve the original greeting text verbatim without adding visual motifs or assumptions about it.
- **Playful Brawl Stars nod:** Keep `100K` as a **small, playful sticker-style decorative badge** tucked lightly near the photo frame margin — never dominating the layout or turning the card into a loud gaming theme.
- **Composition & layout:** Layered cozy desk flatlay: warm glowing fairy-light garland curving softly across the top, slightly arched cream diary page resting on cashmere-latte paper, candle/cup spot illustration peeking at the side, and a washi-taped snapshot placeholder gently tilted beside the bottom half.
- **Color palette:** Cashmere latte `#eadfd5` → `#dfd0c3`, soft cream `#fffcf7`, toasted cocoa ink `#42332d`, candlelight amber `#d69854`, dusty mauve `#a86f6b`, gentle blush shadow `#cbb5a7`.
- **Typography:** `Lora` (warm comforting headings & closing), `Manrope` (soft clean body), `Caveat` (small handwritten sticker/tape accents).
- **Decorative illustrations (Hybrid):**
  - *AI-generated decorative WebP:* Cozy watercolor/gouache spot vignette of a glowing pillar candle, steaming ceramic mug, and folded knitted scarf corner in warm latte-and-amber tones (no people, no extra ambiguous characters).
  - *CSS/SVG:* Curving fairy-light garland with warm glowing bulbs (soft low-contrast breathing, WCAG safe, never flashing), translucent pastel washi-tape strips across the photo corners, tiny playful golden `100K` star-trophy sticker badge with subtle embossed outline.
- **Envelope design:** Soft cashmere pocket-diary envelope with stitched-look border line, warm mauve tab, and an amber candle-stamped wax seal `С`.
- **Personal photo-frame treatment:** Rounded scrapbook snapshot taped at two diagonal corners with translucent dusty-mauve washi tape, paired with the tiny playful golden `100K` star-trophy sticker tucked at the outer corner. Placeholder reads `Місце для особистого фото`.
- **Motion direction:** Calm hygge warmth — gentle breathing bokeh glow behind the fairy lights (extremely slow, WCAG safe), soft diary slide-up reveal. Static under `prefers-reduced-motion`.

---

### 8. Падлюнтій (`padliuntii`) — «Нічний драйв · Альпійська траса»

- **Art direction:** **Playful, cheeky midnight alpine road-trip & snowboarding poster with car/BMW banter** — high-energy and full of friendly humor, explicitly **avoiding a cold, serious corporate/professional racing site aesthetic**. Grounded in playful tone (`дурний падлюнтій`, `лільтус`), cheap fuel (`бензини за маленькою ціною`), BMW joke (`вставити бмвісту`), money, big bright moments, original `FW=1` fireworks, and confirmed themes (cars, mountains, snowboarding).
- **Composition & layout:** Sleek yet cheeky diagonal poster layout: tilted crimson-and-cream stripe header framing a playful tachometer `2027` dial (with cheeky little redline & friendly caption), crisp night-alpine ridge band dividing the greeting card from the rally-pass photo frame, and celebratory spark bursts on open.
- **Color palette:** Midnight asphalt `#0c1624` → `#17263b`, playful racing crimson `#d1323d`, frosty white `#f2f5f9`, brushed aluminum `#99aab9`, warm amber dashboard glint `#e3a948`, icy alpine blue-slate `#344d6b`.
- **Typography:** `Unbounded` (bold playful geometric display numerals & headings with full Cyrillic), `Manrope` (clean readable body), `JetBrains Mono` (odometer/gauge numbers, rally-pass label, humorous tiny fuel readout).
- **Decorative illustrations (Hybrid — AI decorative accent OR crisp playful SVG/CSS):**
  - *AI-generated decorative WebP (optional accent for extra humor/craft):* Stylized cheeky retro-modern illustration of a tiny red sports car drifting along a snowy alpine curve beside a playful mini snowboarder graphic silhouette (matte dark navy background to blend seamlessly, zero real car brand logos/copyrighted emblems, zero personal portraits). *(Can also be pure vector SVG if cleaner — see `implementation_plan.md` for exact tradeoff.)*
  - *CSS/SVG:* Playful tachometer/speedometer `2027` arc with sweeping needle, cheeky diagonal racing stripe, minimal night-mountain silhouette, tiny humorous sticker badges (e.g., fuel-pump drop `∞ / 0₴` joke micro-tag? Wait — keep humor faithful to greeting without inventing numbers: simple fuel icon + `ПОВНИЙ БАК`, tiny checkered flag, witty turn-signal wink nod to BMW humor), snow-drift headlight beams, rally pit-pass lanyard notch.
  - *Canvas effect:* Brief playful crimson-amber-ivory celebratory sparks on open (original `FW=1`).
- **Envelope design:** Matte carbon-slate folio envelope with a bold diagonal crimson stripe, dashed road-marking edge detail, and a brushed gunmetal-and-crimson seal `П`.
- **Personal photo-frame treatment:** Cheeky rally pit-pass / alpine lift-pass badge frame with a simulated lanyard punch-hole notch at top, diagonal micro-stripe corner, and crisp mono label (`PASS · 2027`). Placeholder reads `Місце для особистого фото`.
- **Motion direction:** Snappy, playful dashboard energy — quick needle sweep on the `2027` tachometer arc when opening, crisp diagonal card slide-in, brief crimson-gold sparks. Fully static under `prefers-reduced-motion`.

---

## Shared Non-Negotiable Standards Across All 8 Worlds

- **100% verbatim Ukrainian greeting texts** (exact equality verified against `archive/*.html` by `scripts/build.py --verify`).
- **Exactly one personal-photo placeholder per card**, mapped to `assets/images/<slug>/portrait.webp` and auto-switched to `<img>` (`object-fit: cover`, configurable `objectPosition`) by `scripts/build.py`.
- **Dual static URLs:** `<slug>.html` (`./`) and `<slug>/index.html` (`../`), both returning direct HTTP `200` with static Open Graph tags.
- **Verified live GitHub Pages base:** `https://fradid.github.io/happy-new-year` (no hardcoded `/happy-new-year/` links in HTML).
- **Accessibility & performance:** Semantic `<button>` envelopes, visible `:focus-visible` outlines, `Escape` to close, focus handoff to `#greeting-title` / back to envelope, pause toggle for continuous ambient motion (no `aria-pressed` when label toggles), `prefers-reduced-motion: reduce`, WCAG AA contrast on both light and dark worlds, zero horizontal overflow across `320px`, `390px`, `768px`, and `1440px`, and optimized local WebP decorative assets.
- **Privacy:** `index.html` stays neutral with zero recipient names/links; `<meta>` / OG tags never leak greeting body text.

---

### 9. Уля (`ulia`) — «Цитрусове свято · Теплий феєрверк»

- **Art direction:** Joyful, warm, sparkly plum-and-citrus celebration honoring the godmother (`улюблена хрещена`). Grounded directly in `archive/З Новим роком, Улю!.html` (deep plum `#3a0f45`, tangerine `#e0531f`, cream `#fff9ef`, lemon/party stickers `🎉 🍋 🥳 ✨`, `FW=1` fireworks, and her warm humorous greeting).
- **Composition & layout:** Festive scalloped celebration ticket on a rich plum backdrop: top inline SVG citrus-slice banner (lemon, clementine, leaves, confetti), centered `Comfortaa` heading, balanced two-column message + arched portrait frame, confetti dot divider, warm `Lora` italic closing wish.
- **Color palette:** Royal plum `#3b1347` → `#260a2f`, sunlit cream `#fff9ef`, tangerine `#d9511e`, lemon zest `#f3c63f`, soft lemon glow `#fff4cc`, citrus leaf `#467849`.
- **Typography:** `Comfortaa` (display headings & envelope label, honoring her original font), `Lora` (italic closing), `Manrope` (crisp readable body).
- **Decorative illustrations (Pure CSS/SVG):** Custom inline SVG lemon & clementine slices with botanical leaves, scalloped citrus top/bottom ticket bands, drifting subtle confetti flecks, confetti dot rule. Zero extra raster KB.
- **Envelope design:** Cream citrus-striped packet envelope with bold tangerine flap, tri-color citrus bottom band, and stitched lemon-yellow seal `У`.
- **Personal photo-frame treatment:** Rounded-top arched cameo frame rimmed in lemon gold with a `"Зі святом!"` tangerine ribbon pill overlapping the arch crown. Placeholder reads `Місце для особистого фото`.
- **Motion direction:** Playful gentle floating confetti flecks + brief celebratory lemon/tangerine/cream/green firework bursts on open (`fireworks: true`, matching original `FW=1`). Static under `prefers-reduced-motion`.

---

## Implementation Status

All 9 visual worlds listed above are **implemented and verified locally** in `templates/themes/<slug>.html` and `assets/css/themes/<slug>.css`, using `assets/css/base.css`, `assets/js/core.js`, and 7 optimized local decorative WebP files (`304.9 KB` total). Phase 1 legacy files (`tokens.css`, `envelope.css`, `card.css`, `card.js`, `templates/card.html`) have been removed. `python3 scripts/build.py --verify` (`19` HTML files, `18/18` verbatim matches), local HTTP subpath checks (`19` routes, `20` unique assets, `0` errors), and headless Chrome tests all pass. See `PROJECT_CONTEXT.md` for deployment checklist.
