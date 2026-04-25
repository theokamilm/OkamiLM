<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d0015,100:5b21b6&height=200&section=header&text=OKAMI%20LM&fontSize=56&fontColor=ffffff&fontAlignY=38&desc=Token%20Survival%20Intelligence&descAlignY=60&descColor=a78bfa" />

[![Python](https://img.shields.io/badge/Python-3.10+-5b21b6?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Tests](https://img.shields.io/badge/Tests-98%20passing-22c55e?style=flat-square)](tests/)
[![FastAPI](https://img.shields.io/badge/FastAPI-oracle-5b21b6?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Vue 3](https://img.shields.io/badge/Vue%203-dashboard-5b21b6?style=flat-square&logo=vue.js&logoColor=white)](dashboard/)
[![License](https://img.shields.io/badge/License-MIT-5b21b6?style=flat-square)](LICENSE)

**Will this token survive the next 30 days?**
Rug resistance. Pack loyalty. Liquidity runway. Dev integrity.

**$OKAMI** — `BC6aD3hT4JXWu1G3typdrB4pfWEreyo121zKn3vyBAGS`

</div>

---

## What It Does

OkamiLM is a Solana token survival intelligence engine. It doesn't predict price — it predicts whether a token will still exist next month. Four survival modules analyze the structural health of a token: LP security, holder loyalty, liquidity trend, and developer behavior. One verdict: **APEX → GHOST**.

```
POST /analyze  →  SurvivalReport { verdict, survival_score, risk_flags, metrics, signals }
```

---

## Verdicts

| Verdict | Score | What It Means |
|---------|-------|---------------|
| `APEX`    | 90–100 | Alpha pack. LP locked, devs clean, community growing. |
| `HUNTER`  | 75–89  | Healthy. Strong retention, good runway. |
| `STALKER` | 60–74  | Viable. Cautious optimism — watch the flags. |
| `STRAY`   | 40–59  | Uncertain. Mixed signals, no clear safety. |
| `WOUNDED` | 20–39  | High risk. LP draining, dev selling, holders leaving. |
| `GHOST`   | 0–19   | Already dead. Just hasn't stopped moving yet. |

---

## Survival Modules

Five scoring modules, each 0–100:

| Module | Weight | Measures |
|--------|--------|----------|
| **rug_resistance** | 25% | LP lock %, mint authority status, contract renouncement |
| **pack_loyalty** | 25% | 7d holder retention, top10 concentration, community growth |
| **liquidity_runway** | 20% | LP change trend (7d), sell wall ratio |
| **dev_integrity** | 20% | Dev wallet sell events (7d), token age |
| **survival_pulse** | 10% | 10-pattern check: lp_locked, mint_disabled, dev_clean... |

---

## Install

```bash
pip install okami-lm
```

Or from source:

```bash
git clone https://github.com/theokamiLM/OkamiLM.git
cd OkamiLM
pip install -e ".[dev]"
```

---

## Usage

### Python

```python
from okami.models import TokenProfile
from okami.engine import OkamiEngine

engine = OkamiEngine()

profile = TokenProfile(
    token_address="YourTokenHere",
    lp_locked_pct=80.0,
    top10_holder_pct=24.0,
    dev_sell_events_7d=0,
    liquidity_change_7d=8.0,
    holder_retention_7d=0.85,
    contract_renounced=1,
    mint_disabled=1,
    age_days=32,
    community_growth_7d=12.0,
    sell_wall_ratio=0.22,
    social_sentiment=0.75,
)

report = engine.analyze(profile)
print(report.verdict)         # HUNTER
print(report.survival_score)  # 78.4
print(report.hunt_id)         # C4A9D2E1
for flag in report.risk_flags:
    print(flag)
```

### REST API

```bash
uvicorn okami.server:app --reload
```

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"token_address":"YourCA","lp_locked_pct":80.0,"top10_holder_pct":24.0,"dev_sell_events_7d":0,"liquidity_change_7d":8.0,"holder_retention_7d":0.85,"contract_renounced":1,"mint_disabled":1,"age_days":32,"community_growth_7d":12.0,"sell_wall_ratio":0.22,"social_sentiment":0.75}'
```

### Docker

```bash
docker compose up
# API → http://localhost:8000
# Dashboard → http://localhost:3000
```

---

## Architecture

```
TokenProfile (12 survival signal fields)
       │
       ├─ RugAgent           → rug_resistance   (LP lock, mint, renounced)
       ├─ PackAgent          → pack_loyalty     (retention, concentration, growth)
       ├─ LiquidityRunway    → liquidity_runway  (LP trend, sell wall)
       ├─ DevAnalyzer        → dev_integrity    (dev sells, age)
       └─ SurvivalAnalyzer   → survival_pulse   (10-pattern check)
              │
         OkamiEngine (weighted survival score)
              │
         SurvivalReport { hunt_id, verdict, survival_score, risk_flags, metrics, signals }
```

---

## Intelligence Output

```
[OKAMI-ID: C4A9D2E1]
[RUG] LP LOCKED 80% | Mint: OFF | Renounced: YES
[PACK] Survival patterns: lp_locked, mint_disabled, contract_renounced, dev_clean, holders_loyal, no_sell_wall, community_growing
[DEV] Clean — no sell events in 7d
[VERDICT] HUNTER — 78.4
```

---

## Tests

```bash
pytest tests/ -v           # 98 tests
pytest tests/ --cov=okami
```

---

<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:5b21b6,100:0d0015&height=80&section=footer" />
</div>
