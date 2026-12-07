# 03: Sections and copy

## Section blueprints

1. **Nav:** wordmark left, 3-4 links, a primary CTA right. Collapses to a full-screen sheet on mobile with 48px targets.
2. **Hero:** key art, title lockup, release date as `<time>`, platform badges, one primary CTA (Wishlist) and one ghost (Watch trailer).
3. **Trailer:** poster with a large play button, captions track, transcript link.
4. **Cast:** 4-6 portrait cards: name, role, one-line hook. Alt text describes the character, not "image".
5. **World:** map or location carousel. Keyboard-operable, swipe on touch, never trap focus.
6. **Features/pillars:** 3-4 pillars as big numerals plus one sentence each. No emoji icons.
7. **Editions/pre-order:** price tiers as plain tables with clear differences.
8. **Countdown + signup:** email field with a visible label, inline validation, success state.
9. **Footer:** ratings, legal, socials, newsletter. Include the real age-rating text if the user supplies it.

## Voice

Short declaratives, present tense, concrete nouns. Alternate a punchy line with one factual sentence.

- Good: "Two thieves. One coast. No clean exits."
- Bad: "Unlock the power of an immersive next-generation experience."

Write the date and platforms plainly. Never invent review scores, awards or quotes. Use clearly marked placeholders when the user has not supplied real ones.

## States to design

Default, hover, focus-visible, active, disabled, loading, error, empty and success for every button, input and card. Video load failure falls back to the poster with a link to the trailer.

## Mobile notes

Portrait crops of key art, title lockup scales with `clamp()`, cast becomes a horizontal snap scroller with visible next-card peek, CTA sticks to the bottom safe area.
