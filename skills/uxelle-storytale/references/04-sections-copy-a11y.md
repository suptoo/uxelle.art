# 04: Sections, copy, accessibility

## Section blueprints

1. **Nav:** logo, 3-4 links, a visible CTA. Sticky, 56px+, mobile sheet with 48px targets.
2. **Prologue hero:** character in their world, story hook headline, one CTA, scroll cue.
3. **Chapters (4-6):** scene plus short text. Alternate layout left/right on desktop, stacked on mobile.
4. **Meet the cast:** hero, companion, obstacle, each with a name, trait and a small interaction.
5. **Proof:** real testimonials, press or numbers only if supplied. Never invent them.
6. **Epilogue CTA:** the story's ending becomes the action: "Join Pip's journey" style, but original.
7. **Footer:** parent/guardian info if relevant, contact, legal, accessibility statement.

## Voice

Warm, simple, read-aloud friendly. Short sentences, strong verbs, a little humour. Second person for the visitor, third person for the character. No jargon, no hype words like "revolutionary".

## States

Design default, hover, focus-visible, active, disabled, loading, error, empty, success for every control. Let the character carry empty, loading and error moments with a pose and a plain-language message.

## Accessibility

- Contrast 4.5:1 body, 3:1 large and UI. Check with `scripts/contrast.py`.
- Decorative art `alt=""`, meaningful scenes get real alt text.
- Full story available as text in DOM order, headings in order, one `h1`.
- Interactive 3D has keyboard alternatives, visible focus and no keyboard traps.
- Audio is opt-in with a mute control, captions for any narration.
- Targets 48px, hover not required, drag has a click alternative.
- Dyslexia-friendly option: body font Atkinson Hyperlegible or Lexend, no justified text, line length 45-70ch.
- No flashing over 3 times per second.

## Kids and family notes

No dark patterns, no unexpected links out, minimal data collection, clear age-appropriate language. Follow applicable rules such as COPPA and GDPR-K where relevant, and say so in the report if the user must confirm legal handling.
