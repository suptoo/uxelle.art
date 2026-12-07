# 01: Visual language (open-world trailer)

## Palette directions (choose one)

| Direction | Mood | Core hues (OKLCH) |
|---|---|---|
| Sunset Strip | Hot, nostalgic, beach city | bg `0.16 0.04 300`, sun coral `0.72 0.19 35`, amber `0.82 0.15 80`, magenta `0.62 0.24 355`, teal accent `0.78 0.12 195` |
| Night Neon | Wet streets, clubs | bg `0.12 0.03 270`, hot pink `0.68 0.25 355`, cyan `0.82 0.13 205`, bone text `0.96 0.01 90` |
| Swamp Dusk | Humid, dangerous | bg `0.15 0.03 175`, moss `0.55 0.10 150`, rust `0.60 0.14 45`, cream `0.94 0.03 95` |
| Desert Noon | Bleached, harsh | bg `0.93 0.03 85`, sand `0.82 0.08 80`, sun red `0.58 0.20 30`, ink `0.20 0.02 50` |

Rules: one dominant hue family, one hot accent, one neutral for text. Sunset gradients must run coral to amber or magenta to coral, never the default indigo to purple.

## Type

- **Display:** heavy condensed or wide grotesque, uppercase, tight tracking (`-0.01em`), huge (`clamp(3.5rem, 2rem + 9vw, 11rem)`). Candidates: Anton, Bebas Neue, Big Shoulders Display, Archivo Black, Unbounded.
- **Script accent (one use only):** a brush or neon-sign script for a single word, such as a tagline.
- **Body:** a neutral grotesque (Inter Tight, Manrope, DM Sans) at 16-18px, `line-height: 1.55`.
- **Labels/UI:** small caps mono (JetBrains Mono, Space Mono) for dates, coordinates, platform badges.

## Layout signatures

- Full-bleed hero, one subject, title lockup bottom-left or centred, date under it.
- Poster collage: layered cut-out characters over a gradient sun and skyline silhouette.
- Edge-to-edge sections with hard cuts, not rounded cards. Radius 0-4px.
- Thin 1px rules, registration marks, coordinates and timestamps as texture.
- Cast cards as tall portrait frames with a name plate, slight tilt on hover.
- Generous negative space between loud moments.

## Texture and light

- Film grain (SVG feTurbulence or a 128px PNG tile at 6-10% opacity, `mix-blend-mode: overlay`).
- Sun glare: a radial gradient blob behind the title, animated opacity only.
- Heat haze: a subtle SVG displacement filter on the horizon, off when reduced motion is set.
- Silhouettes: palms, skyline and cars as layered SVG with parallax depth.
- Lens flare: one only. A stack of flares looks like slop.

## Failure modes

- Neon text on busy art with no scrim (unreadable).
- Five fonts. Use display, body, mono.
- Purple haze default gradient.
- Everything shouting at once. Pick one loud thing per viewport.
- Stock "gamer" clichés: glitch text on everything, angular chrome frames.
