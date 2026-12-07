# 01: Visual language (3D cartoon storybook)

## Look families (choose one)

| Look | Feel | Cues |
|---|---|---|
| Clay | Hand-made, soft | Matte surfaces, fingerprints, soft AO, slightly lumpy forms |
| Toy Plastic | Glossy, playful | Rounded bevels, specular highlights, saturated flat colour |
| Paper Cut-out | Layered, crafty | Flat shapes with drop shadows between layers, paper grain |
| Painted Gouache | Illustrated, warm | Brush edges, visible texture, limited palette |

## Palette

Warm, friendly, limited. One sky/background hue, one hero colour, one companion colour, one warm highlight, one dark ink for text (never pure black).

Example (Meadow): bg `oklch(0.96 0.03 95)`, sky `oklch(0.85 0.08 220)`, hero `oklch(0.70 0.17 40)`, leaf `oklch(0.72 0.14 145)`, sun `oklch(0.88 0.14 90)`, ink `oklch(0.28 0.04 270)`.

Avoid the default indigo to purple gradient. Soft sky gradients with close hues are fine.

## Shape and type

- Radius generous: 16-32px on cards, pill buttons, blob dividers.
- Chunky outlines are optional, consistent when used (2-3px ink).
- **Display:** rounded or bookish: Fredoka, Baloo 2, Nunito, Recoleta-style, or a friendly serif such as Fraunces with soft axis.
- **Body:** Nunito, DM Sans or Atkinson Hyperlegible at 18px+, `line-height: 1.6`.
- Hand-lettered accent for one word per chapter, as an SVG or image with real text alongside.

## Light and depth

- Soft key light top-left, rim light in a warm hue, ambient occlusion under every object.
- Shadows are coloured (a darker tint of the surface), never grey.
- Depth through layering: foreground leaves, midground character, background hills with atmospheric haze.

## Characters

One hero, one companion, optional villain or obstacle. Simple silhouettes readable at 64px. Large eyes with a highlight, expressive eyebrows, 3-4 poses (idle, happy, curious, surprised). Name them. Give the hero a want.

## Failure modes

- Generic mascot with no role in the story.
- Photoreal materials mixed with flat illustration.
- Text on busy art.
- 3D that tanks mobile frame rate.
- Cute drowning usability: tiny nav, hidden CTA.
