# 04 — Principles of famous designers, as checkable rules

Each principle is turned into rules you can verify on a screenshot or in code. Read this once per project, then use the checklist at the end.

## Dieter Rams — "Less, but better"
- **Useful**: every element serves the user's job. Ask of each section, "what does the user gain?" If the answer is nothing, cut it.
- **Understandable**: the interface explains itself. Labels beat icons alone; an icon-only button needs `aria-label` and a tooltip.
- **Unobtrusive**: decoration never competes with content. One accent colour, used with intent.
- **Honest**: no fake scarcity, fake counters, fake testimonials, or invented logos and stats.
- **Thorough down to the last detail**: empty, loading, error, 404, focus, and long-content states are designed too.

## Don Norman — *The Design of Everyday Things*
- **Affordances and signifiers**: clickable things look clickable (buttons look pressable, links are underlined or clearly coloured in body text). Non-clickable things never look clickable (no card with a hover lift that goes nowhere).
- **Feedback**: every action responds within 100ms (state change, spinner after 400ms, progress after 1s).
- **Mapping**: controls sit next to what they affect; sliders and toggles move in the direction of the effect.
- **Constraints and error prevention**: disable impossible actions, with a reason shown; use input types and masks (`type="email"`, `inputmode="numeric"`, `autocomplete`).
- **Conceptual model**: same thing, same name, same look, everywhere.

## Refactoring UI — Adam Wathan & Steve Schoger
- Start with too much whitespace, then remove some.
- **Hierarchy through weight and colour, not only size.** De-emphasise secondary text with a softer colour, not a smaller font everywhere.
- Don't use grey text on coloured backgrounds. Use a tint of that background colour instead.
- Labels are a last resort. `$12,400 revenue` beats `Revenue: $12,400`.
- Limit choices: a predefined type scale (about 8–10 sizes), spacing scale, shadow scale (about 5 elevations) and colour palette (8–10 shades per hue).
- Use fewer borders: separate things with spacing, background shifts or shadows.
- Shadows have a light source: vertical offset > blur spread for small elevations; two shadows (one tight, one soft) look real.
- Overlap elements and break the box occasionally to create depth.
- Supercharge the defaults: replace bullets with icons, add accent borders to alerts, colour-code where it carries meaning.

## Gestalt principles
- **Proximity**: space inside a group < space between groups (a ratio of about 1:2 or more). Label-to-input gap < input-to-next-label gap.
- **Similarity**: same function, same style. Primary buttons are identical everywhere.
- **Common region**: cards and backgrounds group related content. Don't box things that aren't related.
- **Continuity and alignment**: every element aligns to something. Count alignment axes; fewer is better.
- **Figure/ground**: the main action stands out clearly from its surroundings.

## Laws of UX (Jon Yablonski)
- **Fitts's law**: important targets are big and close to the thumb or cursor. Primary mobile CTAs go in the bottom thumb zone or are full width.
- **Hick's law**: fewer choices, faster decisions. One primary CTA per view; group nav into ≤ 7 items.
- **Jakob's law**: users expect your site to work like others. Logo top-left goes home, cart top-right, search icon is a magnifier.
- **Miller's law**: chunk information (phone numbers, steps, pricing tiers, 3–5 per group).
- **Doherty threshold**: respond in under 400ms. Use skeletons and optimistic UI.
- **Aesthetic-usability effect**: beauty buys patience, but not forgiveness for broken flows.
- **Von Restorff effect**: the one thing that differs gets remembered. Use it only for the most important element.
- **Serial position effect**: key content goes first and last (hero and final CTA).
- **Peak-end rule**: design the best moment and the final moment (success state, confirmation).
- **Tesler's law**: complexity has to live somewhere. Move it into the system, not onto the user.

## Nielsen's 10 heuristics (quick pass)
Visibility of status · match with the real world · user control (undo, back, cancel) · consistency · error prevention · recognition over recall · flexibility (shortcuts for experts) · aesthetic and minimalist design · help users recover from errors (plain-language messages plus a fix) · help and documentation.

## Apple Human Interface Guidelines (what transfers to web)
- Clarity, deference (UI defers to content), depth (layering conveys hierarchy).
- 44×44 pt minimum touch targets.
- Respect system settings: dark mode (`prefers-color-scheme`), reduced motion, increased contrast (`prefers-contrast`), dynamic type (use `rem`, never lock font size).

## Material Design 3 (what transfers)
- Colour roles (primary, on-primary, container, on-container, surface tones) make theming and dark mode reliable. Name tokens by **role**, not by hue.
- State layers: hover 8%, focus 10–12%, pressed 10–12% overlay of the content colour. Consistent and accessible.
- Motion: emphasised easing for big transitions, standard for small; durations scale with distance travelled.

## WCAG 2.2 AA (non-negotiable)
- Contrast: 4.5:1 for body text, 3:1 for large text (≥ 24px, or ≥ 18.66px bold) and for UI components and focus indicators.
- Focus visible on every interactive element, never hidden by sticky headers (2.4.11).
- Target size at least 24×24 CSS px (2.5.8). uxelle's standard is 44×44 on touch.
- Don't rely on colour alone; provide text alternatives; keep the heading order logical (one `h1`, no skipped levels); label form fields; announce errors (`aria-live` / `aria-describedby`).
- Content reflows at 320px width with no horizontal scroll (1.4.10). Text can be resized to 200%.
- Motion: provide `prefers-reduced-motion` alternatives; nothing flashes more than 3 times per second.

## Typography craft (Bringhurst, Butterick)
- Body 16–20px; line-height 1.5–1.7 for body and 1.0–1.2 for display; measure 45–75 characters.
- Display text needs negative tracking (-0.01 to -0.05em); small uppercase labels need positive tracking (+0.04 to +0.12em).
- Use real typographic quotes and apostrophes (“ ” ‘ ’), en dashes for ranges (2–4), and `…`.
- Prevent orphans in headlines (`text-wrap: balance` for headings, `text-wrap: pretty` for paragraphs).
- Tabular numbers in tables and prices (`font-variant-numeric: tabular-nums`).
- Two families at most; three weights per family in common use.

## Colour craft
- Build palettes in OKLCH for perceptually even steps. Shades of one hue should differ by consistent lightness steps.
- Neutrals carry a slight tint of the brand hue (a cool or warm grey), never dead `#808080`.
- Accent coverage: at most about 10% of the viewport for strong accents (the 60-30-10 rule as a sanity check).
- Dark mode is its own design: lower saturation, elevation shown by lighter surfaces, no pure black or white.

---

## Stage 4 checklist (every item must be "yes" or "justified")
- [ ] Every section serves the user's job (Rams)
- [ ] One clear primary action per view (Hick, Von Restorff)
- [ ] Hierarchy readable in a blurred screenshot (squint test)
- [ ] Proximity: within-group spacing < between-group spacing everywhere
- [ ] All values come from tokens (type, space, colour, radius, shadow, motion)
- [ ] Every interactive element has hover, focus-visible, active and disabled states, plus loading and error where relevant
- [ ] Empty, loading, error and success states are designed
- [ ] Contrast passes AA; focus is visible; touch targets ≥ 44px
- [ ] Headings are in logical order; landmarks (`header`, `nav`, `main`, `footer`) are present
- [ ] Typographic details: balanced headings, real quotes, tabular numbers where numeric
- [ ] Copy is specific to this product (no generic claims, see `06-anti-slop.md` §B4)
- [ ] Honest: no invented logos, stats or testimonials
