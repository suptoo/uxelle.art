# 01 — Style library

Sixteen production-proven styles. Each is specified tightly enough that any agent can rebuild it to the same standard. Read only the section you chose in stage 2.

**Contents**
1. Swiss Precision
2. Editorial Serif
3. Precision Dark (dev-tool / SaaS dark)
4. Soft Product Minimal (Apple-grade)
5. Neo-Brutalism
6. Warm Organic / Craft
7. Bento Modular
8. Data-Dense Pro
9. Spatial Glass
10. Terminal / Retro-Futurist
11. Playful Illustrated
12. Quiet Luxury
13. Kinetic Experimental (agency)
14. Industrial Hardware
15. Civic Trust
16. Immersive 3D Story

**How to read a section**
- **Best for / avoid for**: fit.
- **Tokens**: starting values. Tune them to the brand, but keep the *relationships* (contrast steps, scale ratio, radius logic).
- **Signature details**: the small production moves that make it look real. Implement at least 4 of them.
- **Reference sites**: study them in stage 3. Never clone them.
- **Failure modes**: how this style turns into slop.

Font notes: "(free)" means Google Fonts, Fontshare or open source. Paid fonts are listed with a free substitute. For Bangla and Latin products, pair the Latin face with a Bangla face of similar stroke contrast: **Hind Siliguri / Anek Bangla / Noto Sans Bengali** for sans, **Tiro Bangla / Noto Serif Bengali** for serif. Raise Bangla line-height by about 0.1–0.15 because the conjuncts and matras need room.

---

## 1. Swiss Precision

**Feel**: objective, confident, rational. Grid-led, typographic, almost no decoration.
**Best for**: design studios, architecture, consultancies, developer docs, conferences, portfolios. **Avoid for**: playful consumer apps, kids, food.

**Tokens**
- Type: Neue Haas Grotesk / Helvetica Now (paid) → free: **Inter Tight** with tightened tracking, **Schibsted Grotesk**, **Hanken Grotesk**. One family, 2–3 weights (400/500/700).
- Scale: 1.333 (perfect fourth). Display sizes are huge (clamp(3.5rem, 8vw, 9rem)) with tracking -0.03 to -0.05em and line-height 0.9–1.0.
- Colour: near-black `#111` on off-white `#F4F4F1`. One signal accent at full saturation (Swiss red `#E30613`, signal orange `#FF4F00` or cobalt `#0038FF`), used for <5% of the surface.
- Radius: 0. Shadows: none. Borders: 1px `currentColor` at 100% or 15%.
- Grid: 12 columns with visible logic, asymmetric placement (text on columns 1–5, image on 7–12), generous gutters (24–32px).

**Signature details**
- Numbered sections (`01 / Services`) in tabular numbers.
- Flush-left, ragged-right text. Never centred body copy.
- Hairline rules that align exactly to grid columns.
- Captions in small caps or 11–12px uppercase with +0.08em tracking.
- Images in strict aspect ratios (4:5, 16:9) that snap to grid columns.
- Hover: underline offset animation or a colour swap. No lifts, no shadows.

**Motion**: minimal and precise. 150–250ms, `cubic-bezier(0.2, 0, 0, 1)`, text reveals by line mask.
**References**: Pentagram, Experimental Jetset, Vercel's typography pages, ia.net.
**Failure modes**: becomes "unstyled website" if the grid is not visible and intentional. Huge type with no hierarchy beneath it. Accent overused.

---

## 2. Editorial Serif

**Feel**: literate, considered, cultural. Feels written, not generated.
**Best for**: publications, newsletters, writing tools, research, nonprofits, premium B2B with a point of view, AI products that want to feel human. **Avoid for**: dense dashboards.

**Tokens**
- Type: display serif **Instrument Serif**, **Fraunces** (use the optical-size axis), **Newsreader** or **Gloock**. Paid: GT Super, Editorial New, Tiempos. Pair with a quiet sans for UI (**Geist**, **Manrope**, **Söhne** paid). Body for long reading can be the serif at 18–21px.
- Scale: 1.25 for body sections and 1.5+ jumps for display. Measure 60–72 characters.
- Colour: paper `#FAF7F2` or `#F6F1E9`, ink `#1A1714`, muted ink `#6B635A`. One editorial accent (oxblood `#7A1E1E`, forest `#1F3D2B` or ink blue `#1B2A4A`).
- Radius: 0–4px. Shadows: none. Paper-grain texture at most 3% opacity.

**Signature details**
- Italic serif for emphasis inside sans headlines ("Build *calmly*").
- Drop caps or a large lead paragraph on long reads.
- Bylines, dates and reading time in small caps.
- Pull quotes with hanging punctuation (`text-indent: -0.4em`).
- Footnote-style annotations or sidenotes on wide screens.
- Section breaks with ornaments (❦ or a short centred rule) instead of cards.

**Motion**: slow and graceful. 400–700ms opacity and y-offset of 8–16px for text. Images fade in with a slight scale from 1.03.
**References**: The Browser Company's writing, Stripe Press, The Pudding, Craig Mod, Are.na, Anthropic.
**Failure modes**: Playfair Display plus Montserrat (overused). Serif everywhere, including buttons and tiny UI. Fake "vintage" texture.

---

## 3. Precision Dark

**Feel**: fast, technical, expensive. Built by engineers who care about pixels.
**Best for**: developer tools, AI infrastructure, devops, analytics, crypto infrastructure, B2B SaaS for technical buyers. **Avoid for**: older or non-technical audiences, health, kids.

**Tokens**
- Type: **Geist** + **Geist Mono**, or **Inter Display** with custom settings (`font-feature-settings: "ss01","cv11"`), Berkeley Mono (paid) / **JetBrains Mono** for code.
- Colour: background is never pure black. Use `#08090A`–`#0B0C0E`. Surfaces step up by 2–3% lightness (`#111214`, `#16171A`). Text `#F7F8F8` primary, `#8A8F98` secondary. Borders `rgba(255,255,255,0.06–0.10)`. A single accent (electric blue `#5E6AD2`-ish, lime `#C2F04D` or warm orange `#FF6B35`). Make it your own. Don't default to indigo.
- Radius: 6–10px, consistent. Shadows replaced by 1px inner borders and subtle top highlights (`inset 0 1px 0 rgba(255,255,255,0.04)`).
- Spacing: tight inside components (8/12px), generous between sections (120–160px).

**Signature details**
- Real product UI in the hero (a screenshot or a live component), framed with a 1px border and a faint radial light behind it, not a stock gradient blob.
- Keyboard shortcut chips (`⌘K`) styled like real keys.
- Grid or dot backgrounds masked with a radial fade (`mask-image: radial-gradient(...)`).
- Changelog and "shipped" dates as proof of momentum.
- Code blocks with real, runnable snippets and accurate syntax colours.
- Gradient borders done right: a 1px border via `background: linear-gradient(...) border-box` with a mask, used on 1–2 elements only.

**Motion**: snappy. 120–200ms, `cubic-bezier(0.16, 1, 0.3, 1)`. Spotlight-follow hover on cards (radial gradient at the cursor position via CSS variables). Number tickers for metrics.
**References**: Linear, Vercel, Raycast, Resend, Supabase, Warp.
**Failure modes**: the most cloned style on the web, so slop risk is very high. Avoid the purple-to-blue glow orb, "aurora" backgrounds, every card glowing, neon on neon, and unreadable grey text (#666 on #000 fails contrast).

---

## 4. Soft Product Minimal

**Feel**: calm, premium, effortless. The product is the hero.
**Best for**: consumer hardware and apps, fintech for consumers, productivity, health and wellness apps, premium e-commerce. **Avoid for**: content-dense information products.

**Tokens**
- Type: SF Pro (Apple only) → free: **Inter Display** (tuned), **Manrope**, **Onest**, **Plus Jakarta Sans**. Large, semibold headlines with -0.02em tracking.
- Colour: white `#FFFFFF` and near-white `#F5F5F7` alternating sections. Text `#1D1D1F`, secondary `#6E6E73`. Accent: one brand colour plus a system blue for links (`#0066CC`).
- Radius: large and consistent. 18–28px on media and cards, full pill on buttons. Use continuous-corner (squircle) look where possible.
- Shadows: soft and layered, low opacity (`0 1px 2px rgb(0 0 0 / .04), 0 8px 24px rgb(0 0 0 / .06)`).

**Signature details**
- Product photography or renders on seamless backgrounds, lit consistently.
- One idea per viewport: a headline, one sentence and one visual.
- Sticky secondary nav with section links and a single buy or download CTA.
- Feature specs in big-number "stat" typography (`22 hrs` / battery).
- Image sequences scrubbed on scroll for product reveals.
- Footnote superscripts for claims (credibility).

**Motion**: smooth and physical. 500–900ms for reveals with spring easing, scroll-linked transforms, very subtle parallax (≤ 20px).
**References**: Apple product pages, Things 3, Arc, Revolut, Oura, Teenage Engineering's OP-1 page (for product focus).
**Failure modes**: generic "clean SaaS" with no product visual. Everything centred. Placeholder 3D blobs instead of the product.

---

## 5. Neo-Brutalism

**Feel**: loud, honest, funny, unpolished on purpose (but executed precisely).
**Best for**: indie products, creator tools, Gen-Z consumer apps, hackathons, events, communities. **Avoid for**: finance, health, enterprise trust contexts.

**Tokens**
- Type: chunky grotesques: **Archivo Black / Archivo Expanded**, **Bricolage Grotesque** (use its width axis), **Space Grotesk** (only with care; it's overused), **Cabinet Grotesk**. Monospace accents.
- Colour: high-saturation flat fills (`#FFD23F`, `#FF5D8F`, `#3BCEAC`, `#7B61FF`) on cream `#FFFBEF`. Text and borders pure `#000`.
- Borders: 2–3px solid black on everything interactive. Radius 0 or a fixed 8–12px. Pick one and keep it.
- Shadows: hard offset, no blur (`4px 4px 0 #000`). On press, translate (4px, 4px) and remove the shadow.

**Signature details**
- Stickers, stamps and rotated labels (rotate ±2–4°) with a clear purpose.
- Marquee tickers for social proof or announcements.
- Visible, deliberate grid with thick dividers.
- Buttons that physically "press" (shadow collapses on `:active`).
- Hand-drawn arrows or underlines as SVG, used sparingly.

**Motion**: bouncy, quick. Spring with overshoot. Wiggle on hover for one or two elements only.
**References**: Gumroad, Figma Config microsites, Poolsuite, Mailchimp's old Freddie era (for colour courage).
**Failure modes**: random colour soup. Inconsistent border widths. Unreadable text on saturated fills (check contrast). Everything rotated.

---

## 6. Warm Organic / Craft

**Feel**: human, natural, trustworthy, slow.
**Best for**: food, hospitality, sustainability, wellbeing, local businesses, education, agriculture, handmade goods. **Avoid for**: developer tools.

**Tokens**
- Type: soft serif or humanist display (**Fraunces** with "soft" and "wonk" axes, **Recoleta** (paid) → **Gloock**, **Young Serif**), with **DM Sans** / **Figtree** for UI.
- Colour: earth palette. Clay `#C66B3D`, olive `#6B7A3A`, sand `#EFE6D8`, cream `#FBF7F0`, deep soil `#2B2118`. Derive from real photography of the product.
- Radius: organic, 12–24px, with occasional blob or arch masks (`border-radius: 999px 999px 0 0` arches).
- Texture: real photography, paper grain, risograph-style duotone illustrations.

**Signature details**
- Arch-shaped image masks.
- Handwritten annotations (a real handwriting font such as **Caveat**, sparingly), or scanned marks.
- Ingredient or material callouts with thin leader lines.
- Seasonal or local storytelling sections with real names and places.
- Wavy SVG section dividers matched to the brand's line weight.

**Motion**: gentle, 500–800ms ease-out, slight floating on decorative elements (≤ 6px amplitude, 6s+ loop).
**References**: Aesop (restraint), Oatly (voice), Patagonia (story), Graza, Fishwife.
**Failure modes**: beige-on-beige low contrast. Stock "happy farmer" photos. Too many organic blobs.

---

## 7. Bento Modular

**Feel**: organised, feature-rich, scannable.
**Best for**: feature overviews, product launches, personal sites, dashboards' marketing pages, app showcases. **Avoid for**: as the *entire* page. Use it for one section.

**Tokens**
- Inherits type and colour from the page's primary style (usually 3 or 4). Bento is a *layout system*, not a full aesthetic.
- Grid: 12 columns (desktop) → 6 (tablet) → 1–2 (mobile). Tiles span deliberate units (8+4, 4+4+4, 6+6, 4+8). Gap 12–20px, equal everywhere.
- Radius: one value for all tiles (16–24px). Inner content padding 24–32px.

**Signature details**
- **Every tile shows something real**: a mini live UI, a real metric, an interactive toggle, a short loop. Never just an icon and two lines.
- One hero tile is 2× larger and carries the main message.
- Tiles have different *content types* (chart, quote, image, toggle, code) so the grid has rhythm.
- Micro-interactions inside tiles on hover (the chart animates, the toggle flips).
- On mobile, re-order tiles by importance, not by DOM order of the desktop grid.

**Motion**: staggered entrance (40–60ms stagger), in-tile hover demos.
**References**: Apple's feature recaps, Linear's feature grids, Vercel Ship pages, Raycast.
**Failure modes**: the #1 AI cliché in 2024–2026: equal tiles, each holding an icon, a title and a sentence. A bento grid with nothing to show is a slop signal.

---

## 8. Data-Dense Pro

**Feel**: powerful, efficient, professional. Respects expert attention.
**Best for**: dashboards, admin panels, trading, analytics, CRMs, ops tools, internal tools, monitoring. **Avoid for**: marketing pages to beginners.

**Tokens**
- Type: **Inter** is acceptable here *with* `font-variant-numeric: tabular-nums` and tuned features, or **IBM Plex Sans** + **IBM Plex Mono**, **Geist**. Base size 13–14px, line-height 1.4.
- Colour: neutral greys with 10–12 steps. Status colours that are colour-blind safe (blue/orange rather than only red/green, always paired with icons or text). Data palette from `references/07`'s chart notes or Okabe–Ito.
- Radius: small (4–6px). Density: 28–32px row height in tables, 32–36px controls.
- Borders over shadows. Zebra striping optional; hover row highlight required.

**Signature details**
- Command palette (`⌘K`), keyboard shortcuts shown in tooltips.
- Sticky table headers and first column; column resize; sort indicators.
- Numbers right-aligned, tabular, with consistent decimals and units in a lighter tone.
- Sparklines inline with KPIs; deltas with arrow plus colour plus sign (never colour alone).
- Skeleton loaders that match the real layout; optimistic updates.
- Empty states that teach ("No alerts yet. Alerts appear when…" plus an action).

**Motion**: functional only. 100–150ms. No decorative animation. Respect reduced motion fully.
**References**: Linear (issues), Stripe Dashboard, Vercel dashboard, Bloomberg Terminal (density), Grafana, Retool.
**Failure modes**: marketing-style cards with huge padding in a tool. KPI cards with giant numbers and no context. Charts without labelled axes or units.

---

## 9. Spatial Glass

**Feel**: layered, luminous, futuristic but soft.
**Best for**: media apps, music, OS-like tools, AR/VR, weather, premium consumer. **Avoid for**: text-heavy pages and accessibility-critical flows.

**Tokens**
- Type: **SF Pro / Inter Display / Manrope**, medium weights, high contrast to the background.
- Material: `backdrop-filter: blur(24–40px) saturate(1.4–1.8)`, fill `rgb(255 255 255 / 0.08–0.16)` on dark or `/0.5–0.7` on light, 1px border `rgb(255 255 255 / 0.18)`, specular top highlight.
- Backgrounds: **real** colourful imagery or a slowly shifting mesh gradient derived from brand colours (not default purple/blue).
- Radius: 20–32px, nested radii (inner radius = outer radius − padding).

**Signature details**
- Nested radius math done correctly.
- Glass only on 1–3 layers that float over meaningful content. Never glass-on-glass-on-glass.
- Text on glass always passes 4.5:1. Add a scrim layer if not.
- Depth through scale and blur. Elements further back are slightly smaller and blurrier.
- `@supports not (backdrop-filter: blur(1px))` fallback with a solid surface.

**Motion**: fluid springs, parallax on pointer move (≤ 8° tilt), 300–500ms.
**References**: Apple visionOS and iOS 26 "Liquid Glass" materials, Arc's command bar, Spotify's now-playing.
**Failure modes**: glassmorphism everywhere on a purple gradient. This is a top AI-slop tell. Unreadable contrast. Performance collapse on mobile from stacked blurs.

---

## 10. Terminal / Retro-Futurist

**Feel**: nerdy, cult, insider. Feels like a secret.
**Best for**: developer CLIs, security tools, hacker communities, AI agents, crypto, indie games. **Avoid for**: mass consumer.

**Tokens**
- Type: monospace everywhere or mono plus one display face: **JetBrains Mono**, **IBM Plex Mono**, **Space Mono**, **Departure Mono** (free pixel), **Commit Mono**.
- Colour: phosphor themes. Amber `#FFB000` on `#0D0A00`, green `#33FF66` on `#020A04`, or a modern muted palette (`#E6E1CF` on `#0F1115`). ANSI-like accent set.
- Radius: 0–2px. Borders: ASCII box characters or 1px solid.
- Grid: character grid (`ch` units) so everything aligns to the monospace cell.

**Signature details**
- Real CLI demo: a typewriter-rendered session with a blinking block cursor and realistic output (taken from the actual tool).
- `[ OK ]` / `[WARN]` status tags; ASCII diagrams; `$` prompts.
- Copy-to-clipboard on install commands, with a "copied" state.
- Scanlines or CRT glow at ≤ 4% intensity, disabled with reduced motion.
- Keyboard-first navigation (j/k, `/` to search).

**Motion**: stepped (`steps()` timing), typewriter, cursor blink at 1s.
**References**: Charm (charm.sh), Warp, Fly.io's old pages, Teenage Engineering's TX-6 manual, Ghostty.
**Failure modes**: green-on-black "Matrix" cliché. Fake terminal output that isn't real. Unreadable long paragraphs in mono.

---

## 11. Playful Illustrated

**Feel**: friendly, approachable, memorable.
**Best for**: consumer apps, education, kids and families, onboarding, community, health habits. **Avoid for**: serious finance or legal.

**Tokens**
- Type: rounded or characterful sans: **Nunito**, **Baloo 2** (also has **Baloo Da 2** for Bangla), **Fredoka**, **Gochi Hand** for accents, **Bricolage Grotesque**.
- Colour: 4–5 harmonious brights with one dark anchor; backgrounds in tinted pastels. Ensure text contrast.
- Radius: 16–24px plus pill buttons. Shadows: soft coloured shadows matching the element hue at 20–30%.
- Illustration: **one consistent illustration system** (same stroke weight, palette, perspective, character proportions). Commissioned or generated consistently, never mixed packs.

**Signature details**
- Mascot or character used in empty states, errors and success moments.
- Illustrated spot icons with the same stroke as the UI icons.
- Celebration micro-moments (confetti, a mascot reaction) on real achievements only.
- Hand-drawn underline or circle on one key word per section.

**Motion**: springy (stiffness 300–400, damping 15–20), Lottie or Rive for character animation, playful hover states.
**References**: Duolingo, Headspace, Notion's illustrations, Mailchimp, Pitch.
**Failure modes**: mismatched stock illustration packs ("corporate Memphis" people with tiny heads). Too many colours. Childish when the audience isn't.

---

## 12. Quiet Luxury

**Feel**: restrained, rare, expensive. Says less.
**Best for**: fashion, jewellery, real estate, hotels, architecture, premium services, fragrance. **Avoid for**: utility apps.

**Tokens**
- Type: refined serif or high-contrast didone for display (**Bodoni Moda**, **Cormorant**, **Italiana**, **Playfair Display SC** with care; paid: Canela, Ogg), paired with a thin wide sans (**Jost** 300, **Syne**, **Outfit** 300) in uppercase with +0.15–0.25em tracking for nav and labels.
- Colour: monochrome (`#0E0E0E`, `#F2EFEA`), plus one material tone (champagne `#C8B79A`, deep green `#1E2A24`).
- Radius: 0. Shadows: none. Whitespace is the main material: 160–240px section spacing.

**Signature details**
- Full-bleed editorial photography, art-directed, with real crops.
- Tiny uppercase navigation, a centred logo, minimal CTAs ("Discover", "Enquire").
- Slow image transitions; hover reveals a second product image.
- Thin 0.5–1px rules, generous margins, few words.

**Motion**: slow (800–1200ms), ease-in-out, crossfades, clip-path reveals.
**References**: Aesop, The Row, Aman, Bottega Veneta, Jacquemus.
**Failure modes**: gold gradients, script fonts, too much text, low-res photos (luxury dies with bad imagery).

---

## 13. Kinetic Experimental

**Feel**: bold, artistic, award-worthy. Memorable at the cost of convention.
**Best for**: agencies, portfolios, launches, music, festivals, campaigns. **Avoid for**: task-oriented products and accessibility-first contexts (unless there is a calm fallback).

**Tokens**
- Type: variable fonts with expressive axes (**Bricolage Grotesque**, **Recursive**, **Anybody**, **Big Shoulders**), giant sizes (up to 20vw), mixing widths and weights inside a headline.
- Colour: often 2 colours plus black and white, or a full inversion between sections.
- Layout: break the grid on purpose, with overlap, rotation, sticky stacking and horizontal scroll sections.

**Signature details**
- Variable-font axis animation on hover or scroll (weight or width morph).
- Custom cursor with a clear purpose (shows "Drag", "Play", "View").
- Scroll-pinned chapters, text split into characters for staggered reveals.
- WebGL image distortion on hover (with a static fallback).
- Smooth scroll (Lenis) only if native scroll behaviour is preserved for keyboard and screen readers.

**Motion**: GSAP ScrollTrigger timelines, Lenis, SplitText, 60fps budget.
**References**: Awwwards Site of the Day winners, Locomotive, Active Theory, Resn, Lusion.
**Failure modes**: scroll-jacking that breaks navigation. Unreadable type. 10MB bundles. No reduced-motion path.

---

## 14. Industrial Hardware

**Feel**: engineered, tactile, product-as-instrument.
**Best for**: hardware, IoT, robotics, audio, automotive, engineering tools, CAD and manufacturing software. **Avoid for**: soft lifestyle brands.

**Tokens**
- Type: technical grotesque plus mono: **Space Grotesk** / **Chakra Petch** / **Rajdhani** for labels, **JetBrains Mono** for specs; paid: Neue Haas Unica, Monument Grotesk.
- Colour: aluminium greys (`#E8E8E6`, `#C9C9C6`), black, one signal colour (safety orange `#FF5F00`, Nothing-red `#D71921`).
- Details: dot-matrix or segmented display fonts for readouts (**Doto**, free), screws and grids as subtle decoration.
- Radius: mixed by function (machined 2px corners and full-round knobs), same as real objects.

**Signature details**
- Spec sheets laid out like engineering drawings: dimension lines, callouts, part numbers.
- Exploded-view diagrams (great for "machines working", see `07-motion-and-3d.md`).
- Knob, switch and slider UI with real physical feedback (detents, snap).
- Labels like `FIG. 03`, `REV 2.1`, `MODEL TX-1`.

**Motion**: mechanical. Linear or stepped easings, rotations with detents, exploded and assembled transitions.
**References**: Teenage Engineering, Nothing, Braun (Rams), Rabbit, Analogue, Framework.
**Failure modes**: decorative fake-tech HUDs with no information. Too many readouts.

---

## 15. Civic Trust

**Feel**: clear, accessible, dependable. Gets out of the way.
**Best for**: government, healthcare, banking, insurance, education portals, NGOs, legal, any service used under stress. **Avoid for**: nothing. Its rules are the baseline every style should meet.

**Tokens**
- Type: highly legible sans with open apertures: **Public Sans**, **Atkinson Hyperlegible** (designed for low vision), **Source Sans 3**, **Noto Sans** (with **Noto Sans Bengali** for Bangla). Body 18–19px.
- Colour: high contrast (AAA for body where possible), a single strong brand colour, standard semantic colours plus icons plus text.
- Radius: 0–4px. Large, obvious controls (48px height). Visible focus with a 3px+ outline and offset.

**Signature details**
- One task per page ("one thing per page" pattern), with a clear step indicator.
- Plain-language copy (reading age around 9–12), and an explanation before every form field.
- Error summary at the top of the form, with each error linked to its field.
- Breadcrumbs, a "Back" link, and a visible service phone or contact.
- Works without JavaScript for core flows; works on low-end Android and 3G.

**Motion**: none beyond state feedback.
**References**: GOV.UK Design System, USWDS, NHS.UK, Monzo's help pages, Wise.
**Failure modes**: looking bureaucratic and dated (fix with good typography and spacing, not decoration). Tiny tap targets.

---

## 16. Immersive 3D Story

**Feel**: cinematic, explorable, "how did they do that".
**Best for**: product launches with a physical object, games, automotive, space and science, architecture visualisation, flagship campaigns. **Avoid for**: dashboards, content sites, slow networks as the primary audience.

**Tokens**
- Inherits type from a calm base (Soft Product Minimal or Precision Dark) so the 3D is the star.
- Scene: one hero model (glTF, Draco- or Meshopt-compressed, < 2–3MB), HDRI lighting matched to the brand palette, no more than 2–3 materials.
- Canvas sits behind the semantic HTML content (the text stays real DOM, which is accessible and SEO-friendly).

**Signature details**
- Scroll-driven camera path through 3–5 "stations", each paired with a short copy block.
- The object reacts to the pointer (subtle rotation ≤ 10°) and to the story (explodes, assembles, changes material).
- Poster image while loading, then a progressive upgrade; a static image fallback for reduced motion, low power or no WebGL.
- Performance: cap DPR at 2, pause the render loop when off-screen (`IntersectionObserver`), use `frameloop="demand"` in R3F where possible.

**Motion**: camera eases 1–1.5s, timeline-driven (GSAP plus R3F, or Theatre.js for authored sequences).
**References**: Apple AirPods / Vision Pro pages, Lusion, Bruno Simon, Igloo Inc (Awwwards SOTY).
**Failure modes**: a spinning generic shape with no story (classic AI demo). Huge payloads. Text over busy 3D with no scrim.
