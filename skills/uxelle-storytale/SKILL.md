---
name: uxelle-storytale
description: 3D cartoon storybook web design from uxelle.art. Use when the user asks for a storytelling website, 3D cartoon / Pixar-like / claymation / toy-like style, a mascot-led landing page, a scroll-driven story with chapters, a kids or family brand site, or a "make it feel like a storybook" interface. Produces warm, rounded, tactile visuals, a character and world, chapter-based scroll narrative, optional Three.js / Spline 3D with static fallbacks, and validates accessibility, performance and anti-AI-slop quality.
license: MIT
metadata:
  author: Umor Faruk Supto
  homepage: https://uxelle.art
  version: "1.0.0"
---

# uxelle-storytale: websites that tell a story in 3D cartoon

A specialised style of the core `uxelle` workflow. The page is a story with a character, a world, chapters and an ending, not a stack of marketing sections.

## Workflow

1. **Brief.** Product or brand, the one action, audience age and device, tone (gentle, funny, adventurous), supplied characters or brand art. Existing brand beats this skill's defaults.
2. **Write the story first.** Fill `assets/story-outline.template.md`: hero character, want, obstacle, 4-6 chapters, ending that maps to the call to action. A page with no story arc is just a cartoon-skinned landing page.
3. **Pick the look.** Read `references/01-visual-language.md`: Clay, Toy Plastic, Paper Cut-out or Painted Gouache. Commit to one.
4. **Tokens first.** Adapt `assets/tokens.storytale.css`.
5. **Build the world.** Read `references/02-3d-and-characters.md`. Choose the lightest tech that delivers: CSS/SVG layers, then Lottie/Rive, then Spline, then Three.js / React Three Fiber. Always ship a static fallback.
6. **Choreograph chapters.** Read `references/03-scroll-storytelling.md`. One scene per viewport, one idea per chapter.
7. **Sections, copy, accessibility.** Read `references/04-sections-copy-a11y.md`.
8. **Responsive pass.** `references/05-responsive-matrix.md`. Check every part on mobile, tablet, laptop and desktop. 3D scenes downgrade on mobile, they do not break.
9. **Validate (blocking loop).**
   ```bash
   python3 scripts/slop_scan.py <paths> --tokens <token file> --fail-under 85
   python3 scripts/responsive_audit.py <url or file> --out uxelle-audit/
   python3 scripts/contrast.py --palette <token file>
   ```
   View the screenshots yourself. See `references/06-anti-slop.md`. Max 5 iterations, then report what remains.
10. **Report** with `assets/audit-report.template.md`.

## Non-negotiables

- **Story over spectacle.** Every animation advances the story, explains something or rewards a click. Otherwise delete it.
- **Static fallback for every 3D or animated scene** (poster image, plus text carrying the whole story). Used for reduced motion, low-power, no WebGL and print.
- **Performance:** GLB under 1.5 MB per scene (Draco/Meshopt, KTX2 textures), lazy-load the canvas, cap pixel ratio at 2, pause when off-screen, 60fps on a mid phone or downgrade.
- **Cute is not unreadable.** Text sits on solid or high-contrast plates, never directly over busy illustration. 4.5:1 body, 3:1 large.
- **Original characters.** Do not imitate Pixar, Disney or other studios' characters or marks. Style families are fair, assets are not.
- **Kids audiences:** no dark patterns, no tracking by default, large targets (48px), clear parent-facing information.
- **Anti-slop applies.** No default indigo to purple gradients, no emoji icon rows, no stock-mascot-with-nothing-to-say.

## Reference map

| File | Read when |
|---|---|
| `references/01-visual-language.md` | Choosing look, palette, type, shape |
| `references/02-3d-and-characters.md` | Building characters, scenes, materials, fallbacks |
| `references/03-scroll-storytelling.md` | Chapters, scroll choreography, page-turn, parallax |
| `references/04-sections-copy-a11y.md` | Section blueprints, voice, accessibility |
| `references/05-responsive-matrix.md` | Checking every component per device |
| `references/06-anti-slop.md` | Validation rules and visual checklist |
