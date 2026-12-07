# 07 — Signature creativity: motion, 3D and "machines working"

Correct design gets trust. A signature moment gets remembered. Give every substantial page **one** signature moment plus a consistent motion system. More than one "wow" competes with itself.

## 1. Motion system (define as tokens first)

```css
:root {
  --dur-instant: 100ms;  /* state feedback: press, toggle */
  --dur-fast:    160ms;  /* hover, small UI */
  --dur-base:    240ms;  /* menus, popovers, tabs */
  --dur-slow:    400ms;  /* modals, sheets, page sections */
  --dur-reveal:  700ms;  /* scroll reveals, hero entrance */
  --ease-out:      cubic-bezier(0.16, 1, 0.3, 1);   /* entering: fast start, soft landing */
  --ease-in-out:   cubic-bezier(0.65, 0, 0.35, 1);  /* moving between states */
  --ease-in:       cubic-bezier(0.7, 0, 0.84, 0);   /* exiting */
  --ease-spring:   linear(0, 0.009, 0.035 2.1%, 0.141 4.4%, 0.723 12.9%, 0.938 16.7%, 1.017 20.4%, 1.041 24.4%, 1.028 30.3%, 0.999 40.3%, 1.003 53.3%, 1);
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
}
```

Rules:
- **Purpose test**: each animation must *explain* (where did this come from or go), give *feedback* (it worked), or *delight once* (the signature). Otherwise cut it.
- Exits are faster than entrances (about 0.7×). Bigger distance means a longer duration.
- Stagger lists at 30–60ms per item, capped at about 8 items (then everything else appears together).
- Animate `transform` and `opacity`. Use `will-change` only during the animation.
- Scroll reveals trigger once, at about 15–20% into the viewport, with small offsets (8–24px). Never hide content that's already on screen on load.

## 2. Tool choice (use what's in the stack)

| Need | Use |
|---|---|
| Hover, press, simple transitions | CSS transitions plus tokens |
| Scroll-linked progress (no JS) | CSS scroll-driven animations (`animation-timeline: view()` / `scroll()`), with `@supports` fallback |
| Page/route transitions | View Transitions API (`document.startViewTransition`, cross-document `@view-transition`) |
| React layout animations, shared elements, gestures | **Motion** (formerly Framer Motion): `import { motion, AnimatePresence } from "motion/react"`, `layout`, `layoutId`, `useScroll`, `useTransform`, `useSpring` |
| Complex timelines, pinned scroll stories, SVG morph | **GSAP** + ScrollTrigger (+ SplitText, MorphSVG, now free) |
| Smooth scroll | Lenis, only if keyboard, anchor and screen-reader scrolling still work |
| Character / illustration animation | Rive (interactive, small) or Lottie (dotLottie) |
| 3D | Three.js / **React Three Fiber** + drei; Spline for designer-authored scenes (export and self-host; mind the runtime weight); Theatre.js for authored sequences |
| Framer (the site builder) | If the user builds in Framer, use its native interactions, scroll effects and components; uxelle's rules for tokens, slop and responsiveness still apply |

## 3. "Machines working": recipes

Show the product's *process* as a living mechanism. It explains the product while it delights. Pick the metaphor from what the product actually does.

**Metaphors by product**
- Recruitment / matching → candidates (dots or cards) flowing through filters that light up, then snapping into matched slots.
- Logistics / delivery → a route line drawing across a stylised map, vehicles moving along paths, status chips flipping.
- AI / data pipeline → raw inputs enter, pass through labelled stages (gears or nodes), and come out as structured output (a real example).
- Fintech → money as particles moving between accounts, a ledger writing itself.
- Education → concepts assembling into a structure, a progress engine.
- Hardware / CAD → an exploded view that assembles on scroll; gears with correct ratios.

**Recipe A — SVG gear train (CSS only)**
```html
<svg viewBox="0 0 400 200" role="img" aria-label="Three gears turning together">
  <g class="gear g1" style="transform-origin: 100px 100px"><!-- 12-tooth gear path --></g>
  <g class="gear g2" style="transform-origin: 190px 100px"><!-- 8-tooth gear path --></g>
</svg>
```
```css
.gear { transform-box: view-box; animation: spin var(--period) linear infinite; }
.g1 { --period: 6s; }
.g2 { --period: 4s; animation-direction: reverse; }   /* 8/12 × 6s = 4s: meshed gears respect tooth ratio */
@keyframes spin { to { rotate: 360deg; } }
@media (prefers-reduced-motion: reduce) { .gear { animation: none; } }
```
Craft: correct tooth ratios (meshed gears counter-rotate with period ∝ teeth), slight phase offset so the teeth actually interlock, shadows consistent with the page's light source, and pause when off-screen (`animation-play-state` toggled by `IntersectionObserver`).

**Recipe B — Data pipeline driven by scroll (Motion)**
```tsx
import { motion, useScroll, useTransform } from "motion/react";
const ref = useRef(null);
const { scrollYProgress } = useScroll({ target: ref, offset: ["start end", "end start"] });
const pathLength = useTransform(scrollYProgress, [0.1, 0.6], [0, 1]);
// <motion.path d={pipe} style={{ pathLength }} />  — the pipe draws as you scroll
// stage nodes: light up when pathLength passes their position; show a real input → output example
```

**Recipe C — Conveyor / assembly (GSAP timeline)**
```js
const tl = gsap.timeline({ scrollTrigger: { trigger: ".factory", start: "top top", end: "+=150%", scrub: 0.6, pin: true } });
tl.from(".part", { y: -120, opacity: 0, stagger: 0.15, ease: "power3.out" })
  .to(".belt", { backgroundPositionX: "-400px", ease: "none" }, 0)
  .to(".product", { scale: 1, opacity: 1, ease: "back.out(1.6)" });
```
Always add `gsap.matchMedia()` with a `(prefers-reduced-motion: reduce)` branch that shows the final assembled state statically.

**Recipe D — Exploded view (R3F)**: load a glTF with named parts; for each part, lerp position from `assembled` to `assembled + explodeVector * progress` where `progress` comes from scroll. Add labels with drei `<Html>` that fade in at full explosion.

## 4. 3D rules
- Use 3D only with a story: the product is physical, spatial or a process. A spinning abstract shape is slop.
- Budget: models < 2–3MB (Draco or Meshopt), textures KTX2, at most 1 environment map, DPR capped at `[1, 2]`, `frameloop="demand"` when static.
- Always provide a poster image, a loading state, a no-WebGL fallback and a reduced-motion fallback. Pause rendering when off-screen.
- Text stays in the DOM, layered over or beside the canvas, never rendered into the canvas.
- Test on a mid-range Android phone or with 4× CPU throttling. Keep 60fps on desktop and 30+ on mobile, or ship the fallback on mobile.

## 5. Other signature moves (pick one)
- **Kinetic type**: a variable-font weight or width morph on scroll; split-character stagger on the hero headline (≤ 700ms total).
- **Live product in the hero**: an actually interactive mini-version of the product (a working search, a draggable timeline).
- **Cursor-aware surfaces**: a spotlight gradient following the pointer on cards (CSS variables updated on `pointermove`, pointer devices only).
- **Scroll story**: a sticky visual on one side and steps scrolling on the other, with the visual changing per step.
- **Shared-element transition**: a card expanding into a detail page (`layoutId` / View Transitions).
- **Sound** (rare): off by default, with a visible toggle.

## 6. Performance budget for motion
- Main-thread long tasks < 50ms during animation; no layout thrash (read then write, in rAF).
- JS for motion on landing pages: ≤ about 60KB gzipped unless 3D is the signature.
- Lighthouse performance ≥ 90 on desktop, ≥ 75 on mobile for marketing pages; CLS < 0.1; INP < 200ms.
