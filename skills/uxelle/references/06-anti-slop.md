# 06 — CSS validation rules and the AI-slop catalogue

"AI slop" is the look of an interface assembled from defaults: the statistically average choices a model reaches for when nobody made a decision. Users now recognise it instantly, and it reads as "low effort, not trustworthy". In uxelle it is **forbidden**. Find it, remove it, and loop until it's gone.

Rule IDs in brackets (`[SLOP-GRAD]`) match `scripts/slop_scan.py` output.

---

## §A — CSS validation rules

| ID | Rule | Why |
|---|---|---|
| `TOKEN-COLOR` | Colours come from tokens (custom properties or theme). Raw hex, rgb or hsl appear only in the token file | A system, not guesses; enables theming and dark mode |
| `TOKEN-SPACE` | Spacing, sizing and gaps are on a 4px grid (0, 2*, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128…). *2px and 1px are allowed for borders and hairlines | Rhythm; off-grid values look accidental |
| `SCALE-FONT` | ≤ 10 distinct font sizes per project | A deliberate type scale |
| `SCALE-RADIUS` | ≤ 4 distinct radius values (plus 0 and full/pill) | A consistent shape language |
| `SCALE-SHADOW` | ≤ 5 distinct shadows, defined as tokens | An elevation system |
| `SCALE-COLOR` | ≤ about 24 distinct colour literals in the token file (excluding alpha variants of the same colour) | Restraint |
| `TRANSITION-ALL` | No `transition: all` / `transition-all`. List properties | Performance and unexpected animations |
| `ANIM-LAYOUT` | Don't animate `width`, `height`, `top`, `left`, `margin` or `padding`. Use `transform` and `opacity` | 60fps |
| `MOTION-REDUCE` | If any animation or transition exists, a `prefers-reduced-motion` rule exists | Accessibility, vestibular disorders |
| `FOCUS-NONE` | `outline: none` / `outline-0` only with a `:focus-visible` replacement in the same file | Keyboard users |
| `IMPORTANT` | ≤ 3 `!important` per file (utility frameworks excepted) | Specificity hygiene |
| `ZINDEX` | z-index from a small scale (e.g. 0, 10, 20, 30, 40, 50, 100). No `9999` | Layering system |
| `PX-FONT` | Font sizes in `rem` (or `clamp()` with rem bounds), not px | User zoom and dynamic type |
| `VH-MOBILE` | `100vh` for full-height sections → use `100dvh` / `svh` | Mobile browser chrome |
| `IMG-DIM` | `<img>` has `width`/`height` or `aspect-ratio` | Layout shift (CLS) |
| `ALT` | `<img>` has `alt` (empty `alt=""` for decorative images) | Accessibility |
| `DURATION` | UI transitions 100–500ms; reveals ≤ 1000ms; nothing longer unless it's ambient | Snappy feel |

## §B — The AI-slop catalogue

### B1. Colour and light
- `[SLOP-GRAD]` **Purple/indigo/violet-to-blue or -to-pink gradients** (Tailwind `from-indigo-500 to-purple-600`, `#6366f1 → #8b5cf6`, `#667eea → #764ba2`). This is the single strongest tell. If the brand truly is purple, use it flat, tuned in OKLCH, with a non-default partner colour.
- `[SLOP-GRADTEXT]` Gradient text on more than one heading (`bg-clip-text text-transparent`). At most one, and only if it means something.
- `[SLOP-GLOW]` Glowing orbs or blurred blobs behind the hero (`blur-3xl` circles, "aurora" backgrounds) with no relation to the product.
- `[SLOP-TWDEFAULT]` Unmodified Tailwind default palette as the brand (indigo-600 buttons, gray-500 text, slate everything).
- Neon-on-dark everywhere; every card glowing on hover.
- Pure `#000` backgrounds with `#fff` text at full intensity (harsh), or `#666` on `#000` (fails contrast).

### B2. Layout
- **The default landing-page sequence**: centred hero (badge pill → giant headline → grey subline → two buttons "Get started" + "Learn more") → logo strip → 3 feature cards with icons → stats row → testimonial carousel → pricing → FAQ → CTA band. Every section the same width and centred. *Fix: vary section shapes (asymmetric split, full-bleed, offset grid, sticky scroll story), drop sections that don't earn their place, lead with the product.*
- `[SLOP-CENTER]` Everything centred (`text-center` dominance). Centre only short, ceremonial blocks.
- **Three identical feature cards** with an icon, a bold title and 2 lines of text. *Fix: show the feature (UI snippet, demo, real data), use different card types, or a list with real specifics.*
- **Generic bento**: equal tiles holding icon + text only (see style 7).
- **Uniform section padding** (`py-24` on every section) with no rhythm variation.
- The **"badge pill above the headline"** (`✨ New: AI-powered…`) on every page.
- Floating dashboard mockup tilted in 3D with a gradient glow, when it isn't the real product.

### B3. Components and styling
- `[SLOP-RADIUS]` `rounded-2xl`/`rounded-3xl` on absolutely everything, or many inconsistent radii.
- `[SLOP-SHADOW]` `shadow-xl`/`shadow-2xl` on every card; shadows with no light source.
- `[SLOP-GLASS]` Glassmorphism (`backdrop-blur`) on many elements, especially over a purple gradient.
- `[SLOP-SCALE]` `hover:scale-105` on every card and button. Use it rarely, if at all; prefer colour, border, shadow or content-reveal feedback.
- `[SLOP-EMOJI]` Emoji as feature icons or in headings (🚀 ⚡ ✨ 🎯 💡 🔥). Use a consistent icon set at a consistent stroke, or custom marks.
- `[SLOP-SPARKLE]` The sparkle icon as the symbol for "AI".
- Default unmodified component library look (stock shadcn/ui or MUI with zero customisation): same radius, same grey, same everything. *Fix: re-token radius, colour, type and density to the chosen style.*
- Lucide icons all at 24px/2px stroke dropped in with no relation to the type weight. *Match icon stroke to text weight (1.5px for light UIs) and size to line-height.*
- Inter (or system UI) as the only font with no tuning, used for display and body alike. Inter is fine for product UI; it's slop as the *only* identity choice on a marketing page. `[SLOP-FONT]`
- Overused display picks with no reason: Space Grotesk, Poppins, Montserrat, Playfair + Montserrat, Clash Display everywhere.

### B4. Copy
`[SLOP-COPY]` flags these phrases. They signal that nobody thought about this specific product:
> unlock, unleash, elevate, empower, supercharge, revolutionize, transform your, seamless(ly), effortless(ly), cutting-edge, state-of-the-art, game-changer, next-level, take … to the next level, harness the power, in today's fast-paced world, all-in-one solution, blazing fast, leverage, robust, streamline, delve, tapestry, embark, realm, journey (for software), world-class, best-in-class, innovative solution, your … reimagined, "X, but better", built for the future, designed for you.

*Fix*: say what it does, for whom, with a specific number or noun. "Unlock powerful insights" → "See which job posts get applicants in 24 hours". Headlines should be falsifiable.

- `[SLOP-LOREM]` Lorem ipsum or placeholder text in shipped UI.
- `[SLOP-FAKE]` Fabricated proof: "Trusted by 10,000+ teams", "99.9% uptime", "4.9★ rating", generic avatar testimonials ("Sarah J., CEO"), fake logo walls. *Remove them or mark them clearly as placeholders for the user to fill with real data.*
- Every heading the same shape ("Everything you need to X").
- Button pairs that say nothing specific ("Get Started" / "Learn More"). Name the action: "Post a job free", "See a live demo".

### B5. Motion
- Everything fades up 20px on scroll, the same way, at the same speed.
- Infinite floating or bouncing decorative elements.
- Typewriter headline effects that delay reading.
- Parallax on every layer; scroll-jacking.
- Animations with no reduced-motion path. `[MOTION-REDUCE]`

### B6. Assets
- `[SLOP-PLACEHOLDER]` placeholder image services (placehold.co, via.placeholder, picsum, `source.unsplash.com/random`).
- Mixed illustration styles; "corporate Memphis" people; generic AI-generated 3D shapes (glossy torus, abstract blobs) unrelated to the product.
- AI-generated images with tell-tale artefacts (garbled text, extra fingers, plastic skin, mushy backgrounds), or that pretend to be real customers.
- Inconsistent icon families on one page.

## §C — Visual checklist (do this on the screenshots, every loop)

1. **Squint test**: blur your eyes (or the image). Is the hierarchy obvious, with one clear focal point per viewport?
2. **Logo swap test**: put a competitor's logo on it. If it would still fit, it's too generic. Add product-specific visuals, copy and a signature moment.
3. **"Which AI made this?" test**: could someone guess a model generated it in 2 seconds? Name the exact elements that give it away and remove them.
4. **Rhythm**: do consecutive sections vary in shape, density and background, or is it the same box repeated?
5. **Alignment**: count left edges. Every element should align to a grid line or a sibling.
6. **Type**: are there ≤ 2 families, a clear scale, balanced headings, and no orphan words in headlines?
7. **Colour**: is the accent ≤ about 10% of the surface? Are neutrals tinted? Do states use colour plus another signal?
8. **Detail pass**: icon stroke matches text, radius is consistent, borders are crisp at 1px, images are crisp (2× assets), no fuzzy shadows.
9. **Breakpoints**: compare all 7 screenshots. Did mobile get a *designed* layout or just a stacked one? Is tablet (768/1024) deliberate?
10. **Proof and honesty**: is every claim real, or clearly marked as a placeholder?

## The loop

```
iteration = 1
while iteration ≤ 5:
    run slop_scan.py → fix all errors, fix or justify every warning
    run responsive_audit.py → fix all errors
    view screenshots → run §C → fix
    if scanner ≥ 85 and 0 errors and audit 0 errors and §C all pass: break
    iteration += 1
report: final scores, remaining justified warnings, anything unresolved
```

A justified warning is written down as `rule-id: reason` in the report (for example `SLOP-CENTER: pricing header is ceremonial and short`). The scanner also honours inline suppressions: `/* uxelle-ignore SLOP-RADIUS: pill buttons are brand */` or `{/* uxelle-ignore ... */}` on the same line or the line above. Each suppression needs a reason.
