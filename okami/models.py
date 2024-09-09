from __future__ import annotations
import time
from dataclasses import dataclass, field
from enum import Enum


class OkamiVerdict(str, Enum):
    APEX     = "APEX"     # 90-100  — alpha survival, pack leader
    HUNTER   = "HUNTER"  # 75-89   — strong signals, active pack
    STALKER  = "STALKER" # 60-74   — viable, watching closely
    STRAY    = "STRAY"   # 40-59   — separated from pack, uncertain
    WOUNDED  = "WOUNDED" # 20-39   — bleeding out, high risk
    GHOST    = "GHOST"   # 0-19    — already dead, just hasn't stopped moving


@dataclass
class TokenProfile:
    token_address: str
    lp_locked_pct: float         # 0–100, % of LP locked
    top10_holder_pct: float      # 0–100, % held by top 10 wallets
    dev_sell_events_7d: int      # number of dev wallet sell txs last 7d
    liquidity_change_7d: float   # % change in liquidity last 7d (negative = draining)
    holder_retention_7d: float   # 0–1, ratio of holders who stayed
    contract_renounced: int      # 1 = renounced, 0 = not
    mint_disabled: int           # 1 = disabled, 0 = still active
    age_days: int
    community_growth_7d: float   # % change in holder count last 7d
    sell_wall_ratio: float       # 0–1, proportion of large sell orders
    social_sentiment: float      # 0–1 composite score


@dataclass
class OkamiMetrics:
    rug_resistance: float    # weight 0.25 — LP lock, mint, renounced
    pack_loyalty: float      # weight 0.25 — holder retention, top10 concentration
    liquidity_runway: float  # weight 0.20 — LP change trend, runway health
    dev_integrity: float     # weight 0.20 — dev sells, age, contract behavior
    survival_pulse: float    # weight 0.10 — 10-pattern survival check


@dataclass
class SurvivalReport:
    hunt_id: str
    token_address: str
    verdict: OkamiVerdict
    survival_score: float
    risk_flags: list[str] = field(default_factory=list)
    metrics: OkamiMetrics = field(default=None)
    signals: list[str] = field(default_factory=list)
    timestamp: float = field(default_factory=time.time)
