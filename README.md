# Security Digest 🛡️

**Author:** Rosie Domenech  
**Date:** April 2026  
**Description:** AI-powered daily cybersecurity news digest. Pulls from 12+ threat intel feeds, summarizes each article with Claude AI, and generates a polished HTML report you can open in any browser.

---

## Features

- 📡 **12+ live feeds** — CISA, US-CERT, Krebs, Schneier, SANS ISC, Dark Reading, Bleeping Computer, The Hacker News, SecurityWeek, Recorded Future, and more
- 🤖 **AI summaries** — Claude distills each article into 2-3 actionable sentences
- 🎨 **Beautiful HTML output** — dark-themed newsletter-style digest, ready to share
- 🔴 **Priority ranking** — Government and threat intel sources surfaced first
- 📆 **Configurable lookback** — 1 day default, adjustable

---

## Installation

```bash
git clone https://github.com/RosieDomenech/security-digest.git
cd security-digest
pip install -r requirements.txt
cp .env.example .env
# Add your Anthropic API key to .env
```

---

## Usage

### Generate today's digest
```bash
python main.py
```

### Open in browser automatically
```bash
python main.py --open
```

### Look back 3 days, custom output file
```bash
python main.py --days 3 --output weekly.html
```

### Run without AI (no API key needed)
```bash
python main.py --no-ai
```

### Limit articles per feed
```bash
python main.py --max-per-feed 3
```

---

## Feed Sources

| Source | Category | Priority |
|---|---|---|
| CISA Alerts | Government | 🔴 High |
| CISA Current Activity | Government | 🔴 High |
| US-CERT Bulletins | Government | 🔴 High |
| SANS Internet Storm Center | Threat Intel | 🔴 High |
| Krebs on Security | Threat Intel | 🔴 High |
| Recorded Future Blog | Threat Intel | 🔴 High |
| Schneier on Security | Threat Intel | 🟡 Medium |
| The Hacker News | News | 🟡 Medium |
| Bleeping Computer | News | 🟡 Medium |
| Dark Reading | News | 🟡 Medium |
| SecurityWeek | News | 🟡 Medium |
| Naked Security (Sophos) | News | 🟡 Medium |

---

## Environment Variables

| Variable | Description |
|---|---|
| `ANTHROPIC_API_KEY` | Anthropic Claude API key (optional — use `--no-ai` to skip) |

---

## Automate It

Run daily with cron:
```bash
# Every morning at 7am
0 7 * * * cd /path/to/security-digest && python main.py --open
```

---

## Disclaimer

For informational purposes only. Always verify with primary sources before taking action.
