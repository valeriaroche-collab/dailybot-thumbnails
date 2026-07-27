# Dailybot YouTube Thumbnails Skill

Cursor Agent Skill that generates **YouTube thumbnails** for Dailybot in the
approved product-launch look (Linear / Jira / CLI references).

This is **not** the social/brand images skill. Thumbnails use **blue accents**
and official neutrals — **never** Dailybot marketing orange `#F26522`.

## What's inside

```
SKILL.md              # full recipe (colors, type, layouts, compositing)
assets/               # real Dailybot logos (black + white)
scripts/
  overlay_logo.py     # composite logos + connector
  to_youtube.py       # export 1920×1080
examples/             # approved reference thumbnails
install.sh
requirements.txt
```

## Install (for teammates)

Paste this to your Cursor agent:

> Clone this repo into `~/.cursor/skills/dailybot-thumbnails` and run
> `bash install.sh`:
> https://github.com/valeriaroche-collab/dailybot-thumbnails

Or manually:

```bash
git clone https://github.com/valeriaroche-collab/dailybot-thumbnails.git \
  ~/.cursor/skills/dailybot-thumbnails
bash ~/.cursor/skills/dailybot-thumbnails/install.sh
```

Reload Cursor. Ask for a thumbnail (e.g. “haz una miniatura de Jira”) and the
skill activates.

## What “good” looks like

Open `examples/` before generating:

| Example | Layout |
|---------|--------|
| `ref-linear.png` / `ref-jira.png` | Integration + lockup at cy 0.83 |
| `ref-slack.png` | Chat platform (no INTEGRATION eyebrow) |
| `ref-cli.png` / `ref-cli-dark.png` | CLI + skill pill |
| `ref-agents.png` | Feature (Dailybot-only bottom) |

## Hard rules (same for everyone)

- Accent default `#2F6BFF` — **never** orange `#F26522`
- Official neutrals only (`#FBFBFB`, `#F9FAFA`, `#1A2127`, `#171C21`, `#13181D`)
- English copy on the image
- Composite real Dailybot logos (never draw the robot)
- Bottom lockup `--cy 0.83`
- Final size always **1920×1080** via `to_youtube.py`
