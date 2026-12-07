# 03: Scroll storytelling

## Structure

Prologue (hero, who and where), 4-6 chapters (want, journey, obstacle, help, turn), epilogue (the call to action as the story's ending).

Each chapter has: a number and title, one scene, 1-3 sentences, one interaction, and a clear way to continue.

## Choreography

| Technique | Use | Implementation |
|---|---|---|
| Layered parallax | Depth in scenes | `animation-timeline: view()` or transform on scroll with IntersectionObserver fallback |
| Pinned scene | Camera move through a world | `position: sticky` in a tall wrapper, progress 0-1 drives the camera |
| Page turn | Chapter change | CSS 3D `rotateY` on a page element, 600-900ms, skip under reduced motion |
| Path follow | Character walks across the page | SVG `offset-path` or motion path, tied to scroll progress |
| Reveal on click | Reward curiosity | Hotspots (buttons) open a small story beat |

## Rules

- Never hijack native scroll. Pinning and progress come from layout, not wheel capture.
- Progress is visible: chapter dots or a trail map, clickable and keyboard reachable.
- Deep links per chapter (`#chapter-3`), and back/forward works.
- Motion tokens: `--dur-base: 400ms`, `--dur-story: 900ms`, easing with a gentle overshoot for bouncy feel (`cubic-bezier(0.34, 1.56, 0.64, 1)`), used sparingly.
- One signature moment: the hero character reacts to the visitor (follows the cursor, waves on load, reacts to a click).

## Reduced motion and fallbacks

Under `prefers-reduced-motion`, chapters stack as static scenes with fade-free transitions, characters show a single pose, and parallax is off. The story must read fully with no animation and no 3D.

## Pacing check

Scroll the page at normal speed with no sound. Can a stranger retell the story in one sentence? If not, cut or reorder.
