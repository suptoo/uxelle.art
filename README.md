# uxelle

**Design like a studio. Validate like an engineer.**
An Agent Skill that makes AI coding agents ship interfaces that look hand-crafted, not AI-generated. Website: [uxelle.art](https://uxelle.art)

[![skills.sh](https://skills.sh/b/suptoo/uxelle.art)](https://skills.sh/suptoo/uxelle.art)

```bash
npx skills add suptoo/uxelle.art
```

Works with Claude Code, Cursor, Codex, OpenCode, Gemini CLI, GitHub Copilot, Windsurf and every other agent that supports the open [Agent Skills](https://agentskills.io) format.

---

## Skills in this repo

| Skill | Install | Use for |
|---|---|---|
| `uxelle` | `npx skills add suptoo/uxelle.art --skill uxelle` | Core studio-grade UI design with the 8-stage validate loop |
| `uxelle-gta6` | `npx skills add suptoo/uxelle.art --skill uxelle-gta6` | Cinematic open-world game-trailer sites (neon sunset, bold type, trailer pacing) |
| `uxelle-storytale` | `npx skills add suptoo/uxelle.art --skill uxelle-storytale` | 3D cartoon storybook sites with chapters, characters and scroll narrative |

Install all three: `npx skills add suptoo/uxelle.art --all`. Skill names are lowercase with hyphens, as the Agent Skills spec requires.

## What it does

Most AI-built UIs fail the same way. They look generic, ignore the audience, break on tablets, carry tell-tale "AI" patterns (indigo→purple gradients, emoji feature cards, "Unlock the power of…"), have no memorable moment, and are never compared with real competitors. uxelle fixes each failure with one stage of an 8-stage workflow:

| # | Stage | What the agent does |
|---|---|---|
| 1 | **Style library** | 16 production-grade styles (Swiss Precision, Editorial Serif, Precision Dark, Soft Product, Neo-Brutalism, Warm Organic, Bento, Data-Dense Pro, Spatial Glass, Terminal, Playful Illustrated, Quiet Luxury, Kinetic, Industrial Hardware, Civic Trust, Immersive 3D). Each comes with full tokens, signature details, reference sites and failure modes |
| 2 | **Choose by purpose** | Scores styles against the product's job, audience, *concentration context* (deep focus / browsing / glance / stress), device and culture |
| 3 | **Benchmark audit** | Studies famous sites and Dribbble / Mobbin / Godly / Awwwards, and builds a "steal-sheet" of moves to adapt, never to clone |
| 4 | **Designer principles** | Rams, Norman, Refactoring UI, Gestalt, Laws of UX, HIG, Material 3 and WCAG 2.2, as checkable rules. Every component is checked on mobile, tablet, laptop and desktop |
| 5 | **CSS validation** | Token discipline, 4px grid, type/radius/shadow scales, focus, reduced motion, z-index, image dimensions |
| 6 | **Anti-slop loop** | Scanner, 7-viewport audit and a visual checklist, **repeated until clean** |
| 7 | **Signature creativity** | Motion system, "machines working" animations, Framer-style transitions and 3D, with performance budgets and fallbacks |
| 8 | **Competitive validation** | 10-dimension scorecard against 3 same-type sites. Ships only when it wins |

## Bundled tools

```bash
# Static anti-AI-slop + CSS rule scanner (stdlib only) → score 0–100
python3 scripts/slop_scan.py src/ --tokens src/styles/tokens.css --fail-under 85

# Screenshots at 360/390/768/1024/1280/1440/1920 + overflow, tap targets,
# contrast, alt, broken images, accessible names, keyboard focus, console errors
python3 scripts/responsive_audit.py http://localhost:3000 --out uxelle-audit --full-page

# WCAG contrast for a pair or a whole token palette (hex, rgb, hsl, oklch, oklab)
python3 scripts/contrast.py --palette src/styles/tokens.css
```

`responsive_audit.py` needs Playwright: `pip install playwright && python3 -m playwright install chromium`.

Try the scanner on the included examples:

```bash
python3 skills/uxelle/scripts/slop_scan.py examples/slop            # score 0, 7 errors
python3 skills/uxelle/scripts/slop_scan.py examples/clean --tokens examples/clean/tokens.css   # score 100
```

## Install elsewhere

| Agent / tool | How |
|---|---|
| Any Agent Skills agent | `npx skills add suptoo/uxelle.art` (add `-g` for global, `-a claude-code` etc. to target one agent) |
| Claude Code (plugin) | `/plugin marketplace add suptoo/uxelle.art` then `/plugin install uxelle@uxelle` |
| Claude Code (manual) | `git clone https://github.com/suptoo/uxelle.art && cp -r uxelle.art/skills/* ~/.claude/skills/` |
| Claude.ai / Claude app | Download `uxelle.skill` from Releases → Settings → Capabilities → Skills → upload |
| Cursor / Windsurf / Copilot / others without skill support | Point the agent at `AGENTS.md`, or copy `skills/uxelle/SKILL.md` into the tool's rules file and keep the folder in the repo |

## Repository layout

```
uxelle/
├── skills/uxelle/
│   ├── SKILL.md                 # the workflow (what agents load first)
│   ├── references/              # loaded on demand, stage by stage
│   │   ├── 01-style-library.md      16 styles with full tokens
│   │   ├── 02-style-selection.md    purpose × audience × concentration matrix
│   │   ├── 03-benchmark-audit.md    famous sites + Dribbble method, steal-sheet
│   │   ├── 04-design-principles.md  famous designers → checkable rules
│   │   ├── 05-responsive-matrix.md  every component × every device
│   │   ├── 06-anti-slop.md          CSS rules, slop catalogue, visual checklist, loop
│   │   ├── 07-motion-and-3d.md      motion tokens, machines-working recipes, 3D
│   │   └── 08-competitive-validation.md  scorecard + ship condition
│   ├── scripts/                 # slop_scan.py, responsive_audit.py, contrast.py
│   └── assets/                  # tokens.template.css, brief + report templates
├── examples/                    # slop vs clean demo pages
├── .claude-plugin/              # Claude Code plugin + marketplace manifests
├── AGENTS.md                    # pointer for agents that read AGENTS.md
└── LICENSE                      # MIT
```

## Contributing

New styles are welcome. Each one needs tokens, at least 5 signature details, real reference sites and its failure modes. Scanner rules need a test case in `examples/` and a rule entry in `references/06-anti-slop.md`.

MIT © Umor Faruk Supto

## Official website (Cloudflare Pages)

The site for uxelle.art lives in `site/`. It is plain HTML, CSS and JS with no build step.

1. Cloudflare dashboard, Workers & Pages, Create, Pages, Connect to Git, pick `suptoo/uxelle.art`.
2. Framework preset: None. Build command: leave empty. Build output directory: `site`.
3. After the first deploy, add the custom domain `uxelle.art` under Custom domains.

Or from a terminal: `npx wrangler pages deploy site --project-name uxelle-art`.
