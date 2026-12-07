# 03 — Benchmark audit: famous sites and Dribbble

The goal is to learn *moves* from the best work and turn them into your own. You're building a **steal-sheet**, not a moodboard to copy.

## 1. Choose the benchmark set

- **3–5 category leaders**: the best-designed sites doing the same job for a similar audience (these also become stage 8's competitors).
- **1–2 cross-category exemplars** that use the chosen style brilliantly (see the style's reference list in `01-style-library.md`).
- **1 local or market exemplar** if the product targets a specific region. What does "good" look like to *these* users?

Finding them: search `best <category> websites <year>`, check Awwwards, Godly (godly.website), Land-book, Lapa Ninja, SaaS Landing Page, One Page Love, Siteinspire and Mobbin (apps), and look at who the category leaders are on Product Hunt.

## 2. Audit each site with this lens (10 minutes per site)

Capture screenshots at 390px and 1440px if you have browser tools. Then note:

| Lens | Questions |
|---|---|
| First 5 seconds | What do I understand? What's the one action? What's the proof? |
| Hierarchy | What do I see 1st, 2nd and 3rd? How is it created (size, colour, space, position)? |
| Type system | Families, scale ratio, line-heights, tracking on display text, number styling |
| Colour system | Background steps, text tones, accent usage %, how states are coloured |
| Layout rhythm | Section spacing, grid, how they vary section shapes so the page doesn't repeat |
| Craft details | Borders vs shadows, radius logic, icon style, image treatment, micro-copy |
| Motion | What moves, when, how long, which easing. Does it explain or decorate? |
| Mobile | What did they drop, reorder or redesign (not just stack)? |
| Trust | Proof type: logos, numbers, testimonials, case studies, security, local signals |
| Weakness | Where do they fail? This is your opportunity in stage 8. |

Use the browser's dev tools or `getComputedStyle` (via a script) to read exact font sizes, colours and timings when you can. Precision beats impressions.

## 3. Dribbble and inspiration sources

Dribbble is great for **ideas** and weak for **truth**: many shots have unreadable contrast, impossible layouts, fake data and no responsive story.

- Search: `https://dribbble.com/search/<category>%20<style>` (for example `fintech dashboard dark`, `job board landing page`, `bento grid saas`). Also check `https://dribbble.com/tags/<tag>`.
- Mobbin (real app screens), Refero (real web references, searchable by pattern), Godly and Awwwards (motion and interaction), Land-book (landing pages), Pttrns and Page Flows (flows).
- If a site blocks automated fetching, note it and use the other sources. Don't bypass logins or paywalls.

For each idea you keep, record it and run it through the **reality filter**:
1. Does it pass contrast (4.5:1 body, 3:1 large text and UI)?
2. Does it survive 360px width and real content length?
3. Can it be built with the project's stack within the performance budget?
4. Does it fit the audience's concentration context?

If it fails, adapt it or drop it.

## 4. The steal-sheet (output of this stage)

```
## Steal-sheet — <project>
| # | Source | Move | Why it works | How we'll adapt it (not copy) |
|---|--------|------|--------------|-------------------------------|
| 1 | Stripe | Section dividers angled at -6deg carry the gradient | Creates flow between sections | Use our brand gradient at 4deg on the 2 transition sections only |
| 2 | Linear | 1px borders at 6% white instead of shadows | Crisp depth on dark without blur | Apply to cards and inputs in dark theme |
...
Gaps in competitors we'll exploit: <list from "Weakness" lens>
```

## 5. Ethics and legality

Learn patterns and principles. Never copy text, logos, illustrations, photographs, custom icons or distinctive brand assets. Never imitate a real brand closely enough that users could confuse the two. Fonts must be properly licensed: prefer the free alternatives listed in the style library when the paid original isn't owned.
