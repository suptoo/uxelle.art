# 02 — Choosing a style for purpose, audience and concentration

Pick a style the way a studio does: from the people and the job, not from what's trending.

## Step 1 — Classify the brief on five axes

| Axis | Options |
|---|---|
| **Primary job** | Convert (sell or sign up) · Inform (read or learn) · Operate (do work repeatedly) · Trust (money, health, government) · Express (brand, portfolio, campaign) |
| **Audience expertise** | Expert / technical · Professional non-technical · General public · Children / families · Older adults |
| **Concentration context** | **Deep focus** (desk, long sessions, task-driven) · **Browsing** (curious, comparing, 1–3 min) · **Glance** (mobile, interrupted, seconds) · **Stress** (urgent, anxious, high-stakes) |
| **Primary device** | Mobile-first · Balanced · Desktop-first |
| **Emotional target** | Calm · Confident · Excited · Warm · Premium · Playful · Rebellious |

**Concentration decides most of the design:**
- *Deep focus* → higher density, low motion, keyboard shortcuts, stable layouts. Delight comes from speed.
- *Browsing* → strong hierarchy, scannable sections, one signature moment, clear comparison aids.
- *Glance* → one action per screen, big targets, thumb-zone CTAs, instant load, no hidden interactions.
- *Stress* → maximum clarity, no decoration, explicit reassurance, error prevention, visible human help.

## Step 2 — Score candidates

Score each candidate style 0–3 on: fits the job, fits the audience, fits concentration, fits the emotional target, fits existing brand assets, can be built well in the stack and timeline. Pick the highest. Break ties toward the more legible option.

## Step 3 — Default matrix (starting point, not law)

| Product type | Strong fits | Usually avoid |
|---|---|---|
| Developer tool / API / infrastructure | Precision Dark · Terminal · Swiss | Playful, Quiet Luxury |
| AI product for professionals | Editorial Serif · Precision Dark · Soft Product | Purple glow, glass |
| B2B SaaS (non-technical buyers) | Soft Product · Swiss · Editorial accent · Bento section | Neo-Brutalism (unless brand is bold) |
| Dashboard / admin / internal tool | Data-Dense Pro (+ brand accent) | Any marketing style inside the app |
| Fintech consumer / banking | Soft Product · Civic Trust | Brutalism, Terminal, Kinetic |
| Health / government / insurance | Civic Trust (+ Warm Organic warmth) | Glass, Kinetic, dark-only |
| Education / edtech (students) | Playful Illustrated · Civic Trust base | Quiet Luxury |
| Recruitment / jobs marketplace | Soft Product · Civic Trust base · Bento section | Terminal |
| Marketplace (local services, tuition, logistics) | Civic Trust base + Warm Organic or Playful accent | Kinetic, Glass |
| E-commerce, premium | Quiet Luxury · Soft Product | Bento-only pages |
| E-commerce, mass / D2C | Warm Organic · Neo-Brutalism · Playful | Data-Dense |
| Food / hospitality / local | Warm Organic · Quiet Luxury (fine dining) | Terminal, Precision Dark |
| Agency / portfolio / studio | Kinetic Experimental · Swiss · Editorial | Civic Trust (too plain) |
| Hardware / IoT / robotics / CAD | Industrial Hardware · Immersive 3D · Soft Product | Playful |
| Creator tools / communities / Gen-Z | Neo-Brutalism · Playful · Kinetic | Quiet Luxury |
| Publications / newsletters / research | Editorial Serif · Swiss | Glass, Bento |
| Super-app / multi-service mobile | Soft Product + Civic Trust rules, Bento for service grid | Kinetic |

## Step 4 — Local and cultural fit

- **Script and language**: test with real strings in every supported language. Bangla, Arabic, Devanagari and similar scripts need larger line-height and different font metrics, and some styles (ultra-condensed display, all-caps tracking) don't translate. Use the Latin style for Latin and a matched local face. Never fake-bold or fake-italic a script that lacks those styles.
- **Colour meaning**: red is luck in China, danger in finance UIs, and mourning in some contexts. Green has religious and political associations in several regions. White is mourning in parts of South Asia. Check for the target market.
- **Connectivity and devices**: in markets where low-end Android on slow networks is common (much of South Asia and Africa), lean toward lighter styles. Avoid heavy 3D, big video heroes and stacked blur effects. Budget about 150KB of JS for the first view.
- **Trust signals differ**: local payment logos (bKash, Nagad, UPI, M-Pesa), local phone numbers, physical addresses and recognisable local partners often beat global-style social proof.

## Step 5 — Write the decision

```
Style: <primary> (+ <one accent trait> from <secondary>)
Why: <one sentence linking audience + concentration + job to the style>
Risks to watch: <this style's failure modes from the library>
```
