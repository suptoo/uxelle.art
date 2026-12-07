# 02: Motion and scroll (cut like a trailer)

## Pacing model

Treat each viewport as a shot. A shot has one subject, one motion, one beat of copy.

| Beat | Section | Motion |
|---|---|---|
| Cold open | Hero | Poster fades in, title lockup rises 24px, sun glare breathes |
| Title card | Date and CTA | Stagger 80ms, number count or flip for the date |
| Cast | Character cards | Cards slide in from alternating sides, tilt on hover |
| World | Map or locations | Parallax layers at 0.2 / 0.5 / 1.0 depth |
| Payoff | Trailer embed | Poster click-to-play, never autoplay with sound |
| Close | Countdown and wishlist | Single pulse on the CTA |

## Tokens

```css
--dur-fast: 150ms; --dur-base: 300ms; --dur-slow: 700ms; --dur-cinema: 1200ms;
--ease-out: cubic-bezier(0.22, 1, 0.36, 1);
--ease-cut: cubic-bezier(0.7, 0, 0.2, 1);
```

## Techniques

- **Scroll-linked parallax:** `animation-timeline: view()` for layers, with an IntersectionObserver plus `transform` fallback. Animate `transform` and `opacity` only.
- **Pinned title card:** `position: sticky` with a taller container, not JS scroll capture.
- **Countdown:** compute from a fixed ISO date, render with `Intl` formatting, update each second, expose a static `<time datetime>` for screen readers and pause updates when the tab is hidden.
- **Video hero:** poster `<img>` first, `<video muted playsinline loop preload="none">` loaded after LCP, hidden under reduced motion or data saver (`navigator.connection.saveData`).
- **Cursor glow:** one radial highlight following the pointer, desktop only, off for coarse pointers.
- **Marquee:** slow ticker of platform names, paused on hover and reduced motion.

## Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
  .parallax, .grain, .haze { animation: none; transform: none; }
}
```

## Limits

One signature moment per page. No scroll hijack, no autoplaying audio, no animation that loops forever above the fold except the glare. Keep 60fps: if the frame budget slips on a mid phone, drop the effect.
