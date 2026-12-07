# 02: 3D and characters

## Tech ladder (use the lightest that works)

1. **CSS/SVG layers:** parallax scenes, floating shapes, blob morphs. Cheapest, most accessible.
2. **Lottie / Rive:** character loops and state machines (hover, click, scroll-driven poses). Rive suits interactive mascots.
3. **Spline:** quick interactive 3D embeds with a designer workflow. Export as a lightweight scene, lazy-load.
4. **Three.js / React Three Fiber (+ drei):** custom scenes, scroll-linked camera, toon or clay materials.

Match what the project already uses. Don't add a 3D engine for one floating object that CSS can fake.

## Materials

- **Clay:** `MeshStandardMaterial` roughness 0.9, subtle bump/noise map, soft hemisphere light plus one directional with soft shadows.
- **Toy plastic:** `MeshPhysicalMaterial` clearcoat 0.6, roughness 0.35, saturated colours.
- **Toon:** `MeshToonMaterial` with a 3-step gradient map, optional inverted-hull outline.
- Bake AO and lightmaps where possible. Avoid real-time shadows on mobile.

## Asset budget

| Item | Budget |
|---|---|
| GLB per scene | under 1.5 MB (Draco or Meshopt) |
| Textures | KTX2/Basis, 1024px max, atlas shared props |
| Triangles | under 100k per scene on desktop, under 40k on mobile |
| Canvas DPR | `Math.min(devicePixelRatio, 2)`, 1.5 on low-power |
| Draw calls | under 100 |

## Behaviour

- Lazy-mount the canvas when near the viewport (IntersectionObserver), pause the render loop when off-screen or the tab is hidden (`frameloop="demand"` in R3F where possible).
- Detect capability: no WebGL, `prefers-reduced-motion`, `saveData`, or low `deviceMemory` renders the static poster.
- Pointer parallax is a gentle tilt only, max 6 degrees, disabled on coarse pointers.
- Character states drive the story: idle, curious as the section enters, happy on success, sad on error. Map them to UI states (empty, loading, success).

## Static fallback pattern

```html
<figure class="scene" data-scene="forest">
  <picture><source srcset="forest.avif" type="image/avif"><img src="forest.jpg" alt="Pip the fox peeks out from behind a mossy log in a sunny forest" width="1600" height="900"></picture>
  <canvas hidden aria-hidden="true"></canvas>
</figure>
```

The canvas is decoration. The meaning lives in the alt text and the chapter copy.

## Licensing

Use only models, textures and fonts you made or hold a licence for. Record sources in the report.
