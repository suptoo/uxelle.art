# 08 — Competitive validation: be better than same-type sites

The final gate: put your work next to the 3 sites the user would otherwise use, and be honest about whether it wins.

## Method
1. Take screenshots of your build and of each competitor at **390×844** and **1440×900**, above the fold and full page. (`scripts/responsive_audit.py <url> --viewports 390x844,1440x900 --full-page` works for competitor URLs too. Run it read-only and never submit forms.)
2. If available, run Lighthouse or PageSpeed for each (`npx lighthouse <url> --only-categories=performance,accessibility --quiet --chrome-flags="--headless"`).
3. Score each on the rubric below (1–5), with one line of evidence per score. Score competitors first, so you can't anchor on your own work.

## Rubric (10 dimensions)

| # | Dimension | 5 looks like |
|---|---|---|
| 1 | **5-second clarity** | A stranger can say what it is, who it's for and what to do next |
| 2 | **Hierarchy** | One focal point per viewport; passes the squint test |
| 3 | **Typography** | A deliberate scale, a tuned display, comfortable reading, no orphans |
| 4 | **Colour and contrast** | A distinct palette, restrained accent, AA everywhere |
| 5 | **Craft details** | Consistent radius, icon and stroke; designed states; crisp assets; real micro-copy |
| 6 | **Responsiveness** | Mobile and tablet are *designed*, not stacked; no overflow; thumb-friendly |
| 7 | **Accessibility** | Keyboard path works, focus visible, semantic structure, alt text, reduced motion |
| 8 | **Performance** | Fast first view, no layout shift, light JS |
| 9 | **Motion and signature** | One memorable, purposeful moment; the rest is calm and consistent |
| 10 | **Trust and specificity** | Real proof, specific copy, honest claims, local trust signals where relevant |

## Scorecard (output)

```
| Dimension | Ours | Comp A | Comp B | Comp C | Evidence / note |
|-----------|------|--------|--------|--------|-----------------|
| 5-second clarity | 5 | 4 | 3 | 4 | ours names the job + audience in the H1; B's hero is abstract |
...
| Total /50 | 44 | 38 | 33 | 40 | |
```

## Ship condition
- Ours ≥ every competitor on **every** dimension, and
- clearly better (≥ +1) on **at least 3** dimensions, and
- no dimension below 4.

If you don't meet it, list the losing dimensions, take the specific move from the winner (via the steal-sheet process, adapted, not copied), fix it, and go back to the stage 6 loop.

## Honesty rules
- Never inflate your own scores. If a competitor has real assets you lack (customer logos, years of reviews, professional photography), score it fairly and tell the user what real material would close the gap.
- Proof you fabricated scores 1 on dimension 10, however good it looks.
