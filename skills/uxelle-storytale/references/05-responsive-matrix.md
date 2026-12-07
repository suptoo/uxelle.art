# 05 — Responsive matrix: every part, every button, every device

"Responsive" doesn't mean "stacks on mobile". Each device class is a different *posture*, so design for each one.

## Device classes and breakpoints

| Class | Test widths | Posture | Input |
|---|---|---|---|
| Mobile S | 360 × 800 | one hand, thumb, glance | touch |
| Mobile L | 390–430 × 844–932 | one hand | touch |
| Tablet portrait | 768 × 1024 | two hands or a stand, browsing | touch (+ maybe a keyboard) |
| Tablet landscape / small laptop | 1024 × 768 | mixed | touch or pointer |
| Laptop | 1280 × 800 and 1440 × 900 | desk, focus | pointer + keyboard |
| Desktop wide | 1920 × 1080 (also check 2560) | desk, wide | pointer + keyboard |

Suggested CSS breakpoints (mobile-first, `min-width`): `40rem (640)`, `48rem (768)`, `64rem (1024)`, `80rem (1280)`, `96rem (1536)`. Prefer **container queries** for components (cards, sidebars, tiles) so they adapt to their slot, not to the window.

The awkward zones are **768–1024** (tablets get the most neglect) and **≥ 1920** (content floating in a sea of space). Test them deliberately.

## Global rules
- No horizontal scroll at any width ≥ 320px. Long words, URLs and code must wrap or scroll inside their own container (`overflow-wrap: anywhere` for user content).
- Fluid type: `font-size: clamp(min, preferred-vw-based, max)`. Body never under 16px on mobile (this also stops iOS zooming into inputs).
- Max content width about 1200–1440px for layout; text measure capped at about 70ch regardless of screen.
- Use `100dvh` (not `100vh`) for full-height mobile sections; respect `env(safe-area-inset-*)` on notched devices.
- Hover-only interactions need a touch equivalent. Use `@media (hover: hover) and (pointer: fine)` to gate hover effects.
- Images: `srcset`/`sizes` or `<picture>` with art direction (a different crop on mobile, not just a smaller image); `aspect-ratio` set to prevent layout shift; lazy-load below the fold.

## Component matrix

| Component | Mobile (≤ 640) | Tablet (641–1024) | Laptop / Desktop (≥ 1025) | Never |
|---|---|---|---|---|
| **Header / nav** | Logo + 1 primary CTA + menu button (≥ 44px). Full-screen or sheet menu, focus-trapped, closes on Esc and on link click | Show 3–5 key links inline if they fit, otherwise the menu; CTA stays | Full nav, dropdowns open on click (hover-intent optional), active state visible | Nav links wrapping to 2 lines; hamburger on desktop for ≤ 6 links |
| **Hero** | Headline ≤ 3–4 lines, CTA visible without scrolling at 360×800, visual below or cropped for mobile | Side-by-side only if both halves are ≥ 340px, otherwise stacked | Asymmetric grid, visual large | Headline in 1 word per line; CTA below the fold on mobile |
| **Buttons** | ≥ 44px tall, full width for the primary in forms/sheets, 8px+ gap between targets | ≥ 44px | 36–44px, padding ≥ 1.5× height-ish ratio | Text wrapping inside a button; icon buttons without labels or tooltips |
| **Cards / grids** | 1 column (or a 2-column compact grid for small items) | 2 columns | 3–4 columns; container queries for internals | Orphan last card stretched oddly; unequal heights causing ragged CTAs (use grid + `align-items: stretch` + CTA at bottom) |
| **Bento** | Re-ordered by importance, 1–2 columns | 2 columns with a 1 big + 2 small pattern | 12-column spans | Desktop grid order forced onto mobile |
| **Forms** | Single column, labels above, correct `inputmode`/`autocomplete`, sticky submit for long forms | Single column, max 560px | Single column ≤ 640px (2 columns only for short related fields like first/last name) | Placeholder as label; tiny checkboxes |
| **Tables** | Transform to cards/stacked rows, or horizontal scroll *inside* a container with a sticky first column and a visible scroll hint | Horizontal scroll with sticky first column | Full table, sticky header | Page-level horizontal scroll |
| **Modals / dialogs** | Bottom sheet or full screen, close button ≥ 44px, scrollable body | Centred, max 90vw | Centred, max 560–720px, Esc closes, focus trapped and returned | Modal taller than the viewport with no internal scroll |
| **Tabs / segmented** | Horizontal scroll with fade edges, or a select | Inline | Inline | Tabs wrapping onto 2 rows |
| **Images / media** | Art-directed crop, ≤ 200KB | Medium | High-res, `srcset` | Faces cropped off; text baked into images |
| **Footer** | Accordion groups or 2 columns, large tap targets | 3–4 columns | Multi-column | 40 tiny links |
| **Pricing** | Cards stacked with the recommended plan first or highlighted; feature comparison as an accordion | 2–3 columns | 3–4 columns + comparison table | Comparison table squeezed to unreadable |
| **Sticky elements** | Max one sticky bar (≤ 64px); hide on scroll down, show on scroll up | Same | Sticky header ≤ 72px | Sticky header + sticky banner + sticky CTA eating 40% of a phone screen |

## States to check at each breakpoint
`default · hover (pointer only) · focus-visible · active/pressed · disabled · loading · error · empty · success · long content (2× expected text) · translated content (+30% length, other scripts) · no image / image failed`

## Automated check

```bash
python3 scripts/responsive_audit.py http://localhost:3000 --out uxelle-audit/
python3 scripts/responsive_audit.py ./dist/index.html --out uxelle-audit/ --full-page
```

It reports, per viewport: horizontal overflow (and the culprit elements), tap targets under 44px (touch viewports) or 24px (pointer), text under 12px, low-contrast text, images without `alt`, buttons and links without accessible names, missing focus-visible styles, and console errors. It also saves screenshots. **Look at every screenshot.** The script can't judge rhythm, balance or beauty, but you can.
