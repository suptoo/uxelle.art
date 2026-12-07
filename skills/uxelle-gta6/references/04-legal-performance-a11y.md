# 04: IP safety, performance, accessibility

## IP safety

- Do not use Rockstar Games, Take-Two, "Grand Theft Auto", "GTA", "Vice City", or any of their logos, characters, screenshots, fonts (Pricedown and similar), music or marketing copy in shipped work unless the user proves they hold the rights.
- Create an original game or brand name, original characters and original art. Mood, palette and pacing are fair inspiration. Assets are not.
- If the user supplies licensed assets, use them as given and do not alter trademarks.
- Add a short footer disclaimer when the site is a fan or concept project: "Concept design. Not affiliated with any publisher."

## Performance budget

| Metric | Target |
|---|---|
| LCP | under 2.5s on a mid phone, 4G |
| CLS | under 0.1 (set width/height or aspect-ratio on all media) |
| INP | under 200ms |
| Hero poster | under 250 KB, AVIF/WebP with `fetchpriority="high"` |
| JS | under 200 KB gzipped (excluding optional 3D) |
| Fonts | max 3 files, `font-display: swap`, preload display font only |

Lazy-load everything below the fold. Use `content-visibility: auto` on heavy sections.

## Accessibility on dark neon

- Body text 4.5:1, large text 3:1, UI borders 3:1. Verify with `scripts/contrast.py`.
- Neon accents for decoration only unless they pass contrast on their background.
- `:focus-visible` ring 2px offset 2px in a hue that passes 3:1 on both dark and bright regions.
- No flashing content above 3 flashes per second (WCAG 2.3.1). Avoid strobe effects entirely.
- Video: captions, transcript, pause control, no autoplay with sound.
- Countdown: do not announce every second with `aria-live`. Announce only on request or at milestones.
- Semantic landmarks, one `h1`, skip link, real buttons and links.
