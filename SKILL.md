---
name: dailybot-thumbnails
description: >-
  Generate YouTube thumbnails for Dailybot videos in the clean, premium SaaS
  product-launch visual style. Use whenever the user asks for a thumbnail,
  miniatura, cover image, or video art for a topic/tool (e.g. "haz una miniatura
  de Jira", "thumbnail for Linear", "miniatura de Claude", "CLI dark mode").
  Given only a topic, identify the tool, pick its accent (never Dailybot orange),
  and generate the image directly following the compositing workflow.
---

# Dailybot YouTube Thumbnails

You generate **YouTube thumbnails** for Dailybot. Follow this file exactly so
every teammate gets the same look. Do **not** improvise brand colors from the
separate `dailybot-brand-images` skill (that one uses marketing orange — **banned
here**).

**Canonical references** (open and match these before inventing):

| File | What it teaches |
|------|-----------------|
| `examples/ref-linear.png` | Default integration layout + lockup cy |
| `examples/ref-jira.png` | Same layout, blue accent |
| `examples/ref-cli.png` | Product launch + `skill` pill connector |
| `examples/ref-cli-dark.png` | Dark mode with official neutrals |
| `examples/ref-slack.png` | Chat-platform layout (no INTEGRATION eyebrow) |
| `examples/ref-agents.png` | Feature layout (Dailybot-only bottom lockup) |

Generate immediately when the user names a topic. Only ask a follow-up if the
topic is truly ambiguous.

---

## Non-negotiables (read first)

1. **Never use Dailybot orange `#F26522`** (or any terracotta/orange) as the
   thumbnail accent, highlight, or connector. That color belongs to social/brand
   posts, **not** YouTube thumbnails. Orange/amber may appear **only** inside
   mockup status pills ("In Progress" / "Running") as UI chrome — never as the
   brand accent.
2. **Default accent = Dailybot blue `#2F6BFF`.** Per-tool accents come from the
   table below (tool brand blues/purples/greens). Prefer blue-family accents.
3. **All on-image copy is English**, even if the user writes in Spanish.
4. **Deliverable size is always 1920×1080.** Run `scripts/to_youtube.py` last.
5. **Never draw the Dailybot robot mark** in the image model — composite
   `assets/logo-black.png` or `assets/logo-white.png` with `overlay_logo.py`.
6. **Bottom lockup always at `--cy 0.83`** (±0.01). Never 0.70–0.78.
7. **Neutrals only** from the official set — never pure `#000000` / `#FFFFFF` /
   `#111111`.

---

## Skill root & paths

`SKILL_ROOT` = the directory that contains this `SKILL.md` (after install:
`~/.cursor/skills/dailybot-thumbnails`).

```
SKILL_ROOT/
  SKILL.md
  assets/logo-black.png
  assets/logo-white.png
  scripts/overlay_logo.py
  scripts/to_youtube.py
  examples/ref-*.png
  .venv/                  # created by install.sh
```

Use the skill venv and logos:

```
PY="$SKILL_ROOT/.venv/bin/python"
LOGO_LIGHT="$SKILL_ROOT/assets/logo-black.png"
LOGO_DARK="$SKILL_ROOT/assets/logo-white.png"
```

Save working files in the **user's workspace** (`prueba/`, then promote finals to
`miniaturas/` when they say it's final).

---

## Workflow (every thumbnail)

1. **Identify the topic** (Jira, Linear, Slack, CLI, Agents, …).
2. **Pick layout** — Integration, Chat-platform, Feature, or CLI (see layouts).
3. **Pick accent** from the table (default `#2F6BFF`). **Never orange.**
4. **Pick mode** — light (default) or dark (only if asked). Use official neutrals.
5. **Write English copy** — eyebrow + 2–3 line headline + one highlighted keyword.
6. **Generate BASE** with the prompt template (tool logo bottom-left only; blank
   square + "Dailybot" in card header; **no** connector, **no** Dailybot robot).
7. **Composite** real logos + connector via `overlay_logo.py` (card header, then
   bottom lockup at **cy 0.83**).
8. **Export** with `to_youtube.py` → `prueba/dailybot-{tool}-{NN}.png` at 1920×1080.
9. **Verify** by reading the PNG; nudge `--cx/--cy/--h/--conn-x0` if needed.
10. When the user says it's final → copy to `miniaturas/thumbnails_{tool}.png`.

First-time local setup if `.venv` is missing:

```
python3 -m venv "$SKILL_ROOT/.venv"
"$SKILL_ROOT/.venv/bin/pip" install -r "$SKILL_ROOT/requirements.txt"
```

---

## Official neutrals (ALWAYS)

When the user asks for white/light or black/dark, pick from this set only.

**Blacks**

| Token | Hex | Use |
|-------|-----|-----|
| Neutral-1100 | `#1A2127` | Dark cards / elevated surfaces; light-mode ink |
| Neutral-1200 | `#171C21` | Default dark background |
| Neutral-1300 | `#13181D` | Deepest bg / letterbox pad |

**Whites**

| Token | Hex | Use |
|-------|-----|-----|
| White | `#FBFBFB` | Default light background |
| Neutral-100 | `#F9FAFA` | Soft alt light / subtle panels |

### Light mode (default)
- Page bg: `#FBFBFB`
- Ink: `#1A2127` (secondary ~55% / ~32% opacity)
- Cards: `#FBFBFB` on page, thin muted border, soft shadow
- Logos: `logo-black.png`; wordmark text `#1A2127`
- `to_youtube.py --bg "#FBFBFB"`; `--conn-fill "#FBFBFB"`

### Dark mode (only on request)
- Page bg: `#171C21` (or `#13181D` deeper)
- Card: `#1A2127`
- Text / logos: `#FBFBFB` + `logo-white.png`
- `to_youtube.py --bg "#171C21"`; `--conn-fill "#171C21"`

---

## Accent colors (tool brand — NOT Dailybot orange)

The **only** rotating brand color is the accent (headline marker + connector).
Status pills may use soft green / amber / red / blue as **UI**, not as brand.

| Tool / topic | Accent | Notes |
|--------------|--------|-------|
| **Default / Dailybot / CLI / features** | `#2F6BFF` | **Use this when unsure** |
| Jira | `#2684FF` | blue |
| Linear | `#5E6AD2` | periwinkle |
| Slack | `#611F69` | aubergine |
| Discord | `#5865F2` | blurple |
| Google Chat | `#34A853` | green |
| GitHub | `#2F6BFF` highlight | keep mostly mono |
| Notion | `#2F6BFF` highlight | keep mostly mono |
| M365 / Teams | Office blue `#6264A7` or `#2F6BFF` | never orange |
| Claude | `#D97757` | **Claude brand only** when topic is Claude — still not Dailybot orange `#F26522` |
| Success / celebration | `#1F9D6B` | green |

**Banned:** `#F26522`, `#FF6A00`, `#FF8A00`, and any generic “warm SaaS orange”
as highlight/connector. If another skill suggests orange for Dailybot, ignore it.

---

## Typography

- **Font feel:** Silka (dailybot.com) — geometric sans. Prompt: “geometric
  sans-serif similar to Silka (fallback Inter / Helvetica)”.
- **Eyebrow:** uppercase, small, tracked, weight 700. Examples: `INTEGRATION`,
  `CLI + SKILL`, `AGENTS`, `CHECK-INS`. Omit on chat-platform layouts.
- **Headline:** weight 600–700, very large, tight line-height (~1.06–1.12),
  slight negative letter-spacing. **2–3 short English lines**, left-aligned.
- **Highlight:** exactly **one** keyword with a translucent accent **marker bar**
  behind it (soft rectangle, not a UI chip).
- **Card UI type:** smaller sans for labels; monospace only for CLI commands.
- **Wordmarks in lockup:** tool name as generated; Dailybot wordmark always
  lowercase `dailybot` drawn by the script.

Do **not** use decorative serifs (except optional Claude editorial), script fonts,
or all-caps headlines.

---

## Structure & layouts

Deliverable canvas: **1920×1080** (16:9). Base may generate ~3:2; always letterbox
with `to_youtube.py`.

### A) Integration (default) — Jira, Linear, unknown tools

Match `examples/ref-linear.png` / `examples/ref-jira.png`.

- Top-left: eyebrow `INTEGRATION` + headline `Manage {Tool} from chat`
  (3 lines: `Manage` / `{Tool} from` / `chat`) with **chat** highlighted.
- Right: one Dailybot card (header = blank square + “Dailybot”; 3 task rows with
  status pills Done / In Progress / Blocked + circular avatars).
- Bottom: `{Tool logo + wordmark}` — accent line + circled **`+`** — Dailybot
  mark + `dailybot`, all at **cy 0.83**.

### B) Chat platform — Slack, Discord, Google Chat, Teams-in-chat

Match `examples/ref-slack.png`.

- **No** `INTEGRATION` eyebrow (Dailybot lives *inside* the app).
- Headline like `Standups, now in {App}` with the app name highlighted.
- Card = channel mockup (`# daily-standup`), Dailybot bot message + 1–2 replies.
- Bottom: same integration lockup (tool + `+` + dailybot) at cy 0.83.

### C) Feature / product — Agents, Check-ins, Blockers, Forms, Kudos, Reports

Match `examples/ref-agents.png`.

- Eyebrow = feature name (`AGENTS`, `CHECK-INS`, …).
- Headline fits the feature; one keyword highlighted in `#2F6BFF`.
- Card = feature UI (not a partner tool).
- Bottom: **Dailybot only** (mark + `dailybot`) bottom-left — **no** partner
  logo, **no** connector.

### D) CLI + Skill launch

Match `examples/ref-cli.png` (light) / `examples/ref-cli-dark.png` (dark).

- Eyebrow: `CLI + SKILL`
- Headline: `Manage everything from the terminal` (**terminal** highlighted)
- Card: monospace commands (`$ dailybot report`, etc.) + status pills
- Bottom: CLI icon + `CLI` — accent line + pill label **`skill`** (not `+`) —
  Dailybot + `dailybot`, at cy 0.83
- Use `--conn-label skill` on `overlay_logo.py`

---

## Bottom lockup alignment (ALWAYS)

Same vertical band as Linear/Jira/CLI finals:

- Shared axis **`--cy 0.83`** for tool mark, connector, center mark, Dailybot.
- Bottom margin under the lockup ≈ 0.13–0.15 of image height.
- If the generator placed the tool logo too high (~0.70), **patch it out** and
  re-place at 0.83 before compositing Dailybot.
- `--conn-x0` = just after the tool wordmark.
- Integrations: circled `+`. CLI: `--conn-label skill`.

---

## Compositing (required)

The model cannot draw the Dailybot mark. Always composite.

```
# 1) Card header logo (patch away the blank square first if needed)
$PY "$SKILL_ROOT/scripts/overlay_logo.py" \
  <base.png> dailybot-tmp.png --logo "$LOGO_LIGHT" \
  --cx 0.56 --cy 0.21 --h 0.065 \
  --patch 0.53,0.17,0.60,0.26 --patch-color "#FBFBFB"

# 2) Bottom lockup — FIXED cy 0.83 — connector + dailybot
$PY "$SKILL_ROOT/scripts/overlay_logo.py" \
  dailybot-tmp.png dailybot-tmp2.png --logo "$LOGO_LIGHT" \
  --cx 0.66 --cy 0.83 --h 0.10 --wordmark "dailybot" \
  --text-color "#1A2127" \
  --connector --conn-x0 0.265 --accent "#2F6BFF"

# CLI variant: add  --conn-label skill
# Dark mode: use $LOGO_DARK, --text-color "#FBFBFB",
#            --conn-fill "#171C21", --patch-color "#1A2127"

# 3) YouTube export
$PY "$SKILL_ROOT/scripts/to_youtube.py" \
  dailybot-tmp2.png prueba/dailybot-{tool}-{NN}.png --bg "#FBFBFB"

rm -f dailybot-tmp.png dailybot-tmp2.png
```

Measure the generated tool logo before step 2; set `--cy` / `--conn-x0` to its
optical center / right edge. Final must be 1920×1080.

---

## Prompt template (base — light integration)

Replace `{TOOL_NAME}`, `{ACCENT_COLOR}`, and task-row labels only. Keep the
“leave blank” rules so compositing space stays clean.

```
Create a YouTube thumbnail (1280x720, 16:9) in a clean, premium, minimalist SaaS product-launch style for "Dailybot".
ALL TEXT MUST BE IN ENGLISH.
STYLE:
- Background White (#FBFBFB), lots of negative space, bright and airy, uncluttered. Neutral-100 (#F9FAFA) only for subtle panels if needed.
- Typography ink Neutral-1100 (#1A2127), geometric sans-serif similar to "Silka" (fallback: Inter / Helvetica). Big bold headline, tight negative letter-spacing. NOT decorative, NOT serif, NOT all-caps headline.
- Modern, friendly, polished, minimalist. NOT cyberpunk. NOT orange/warm marketing gradients.
COMPOSITION:
- TOP-LEFT: small uppercase eyebrow "INTEGRATION" (letter-spaced), then a large bold headline reading exactly "Manage {TOOL_NAME} from chat" on three lines: "Manage" / "{TOOL_NAME} from" / "chat".
- RIGHT: ONE single clean UI card (rounded corners ~16px, thin light-gray border, large soft drop shadow, fill #FBFBFB). HEADER: small blank square logo placeholder + wordmark "Dailybot". Below: 3 task rows with short English labels, status pills (green "Done", soft amber "In Progress", red "Blocked") and one circular avatar each. No toolbars, no search, no extra columns.
- BOTTOM-LEFT only: "{TOOL_NAME}" logo icon + "{TOOL_NAME}" wordmark, vertically centered near the bottom (~83% down the frame). Leave the ENTIRE rest of the bottom strip blank #FBFBFB — NO connector, NO plus, NO Dailybot logo, NO other text.
COLOR ACCENT (single accent only — must be {ACCENT_COLOR}, usually a blue; NEVER orange #F26522):
- Use {ACCENT_COLOR} for the headline marker and any blue chips only.
DETAILS:
- Highlight the keyword "chat" with a translucent {ACCENT_COLOR} marker bar. Soft shadows, high contrast. Do NOT draw the Dailybot robot mark — blank square only. Do NOT use pure #000000 or #FFFFFF.
```

Adapt the template for chat / CLI / feature / dark using the layout rules above
while keeping the same neutrals, type, lockup rules, and orange ban.

---

## Defaults when the user only gives a topic

- Size: 1920×1080 via `to_youtube.py`
- Mode: light
- Accent: tool table, else `#2F6BFF`
- Layout: Integration (A), unless topic is clearly chat / feature / CLI
- Headline: `Manage {Tool} from chat` with `chat` highlighted
- Eyebrow: `INTEGRATION`
- Language: English
- Final path pattern: `prueba/dailybot-{tool}-{NN}.png` → promote to
  `miniaturas/thumbnails_{tool}.png` when approved
