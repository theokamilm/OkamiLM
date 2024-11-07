# OkamiLM — Project Context

## What is this

Solana token survival intelligence engine. Analyzes whether a token will survive the next 30 days — not trajectory prediction, but rug resistance, holder retention, liquidity runway, and dev integrity scoring. APEX → GHOST verdicts.

"Okami" — wolf. The pack knows who survives and who doesn't.

## Stack

- **Python 3.10+** — Core survival engine, 98 tests
- **TypeScript** — CLI analysis client
- **Vue 3** — Real-time survival dashboard
- **FastAPI** — REST oracle (`POST /analyze`)
- **Docker** — Container deployment

## Verdicts

| Verdict | Score | Signal |
|---------|-------|--------|
| APEX    | 90–100 | Alpha pack — strongest survival indicators |
| HUNTER  | 75–89  | Active and healthy, pack is loyal |
| STALKER | 60–74  | Viable, cautious optimism |
| STRAY   | 40–59  | Separated from pack, uncertain |
| WOUNDED | 20–39  | Bleeding out, high rug risk |
| GHOST   | 0–19   | Already dead, hasn't stopped moving |

## Core Metrics (0–100)

- **rug_resistance** (25%) — LP lock %, mint disabled, contract renounced
- **pack_loyalty** (25%) — holder retention 7d, top10 concentration, community growth
- **liquidity_runway** (20%) — LP change trend, sell wall pressure
- **dev_integrity** (20%) — dev sell events 7d, token age
- **survival_pulse** (10%) — 10-pattern survival check

## Key Files

| Path | Role |
|------|------|
| `okami/models.py` | TokenProfile, OkamiVerdict, OkamiMetrics, SurvivalReport |
| `okami/engine.py` | OkamiEngine — analyzes profile, returns SurvivalReport |
| `okami/agents/rug_agent.py` | LP lock, mint, renounced scoring |
| `okami/agents/pack_agent.py` | Holder retention + community scoring |
| `okami/analyzers/liquidity_runway.py` | LP drain rate + sell wall |
| `okami/analyzers/dev_analyzer.py` | Dev sell events + age |
| `okami/analyzers/survival_analyzer.py` | 10-pattern survival check |
| `okami/server.py` | FastAPI POST /analyze |
| `ts/cli.ts` | TypeScript CLI client |
| `dashboard/` | Vue 3 dashboard |

## Running

```bash
pip install -e .
uvicorn okami.server:app --reload
```

## Testing

```bash
pytest tests/ -v           # 98 tests
pytest tests/ --cov=okami
```
