from __future__ import annotations
from ..models import TokenProfile

_SURVIVAL_PATTERNS: dict[str, object] = {
    "lp_locked":          lambda t: t.lp_locked_pct >= 70,
    "mint_disabled":      lambda t: t.mint_disabled == 1,
    "contract_renounced": lambda t: t.contract_renounced == 1,
    "dev_clean":          lambda t: t.dev_sell_events_7d == 0,
    "holders_loyal":      lambda t: t.holder_retention_7d >= 0.80,
    "lp_growing":         lambda t: t.liquidity_change_7d >= 5,
    "low_concentration":  lambda t: t.top10_holder_pct <= 30,
    "community_growing":  lambda t: t.community_growth_7d >= 10,
    "no_sell_wall":       lambda t: t.sell_wall_ratio <= 0.30,
    "battle_tested":      lambda t: t.age_days >= 30,
}


class SurvivalAnalyzer:
    """Pattern-based survival check — 10 binary survival signals."""

    def score(self, t: TokenProfile) -> float:
        passed = sum(1 for fn in _SURVIVAL_PATTERNS.values() if fn(t))  # type: ignore[operator]
        return round(passed * 10.0, 1)

    def active_patterns(self, t: TokenProfile) -> list[str]:
        return [name for name, fn in _SURVIVAL_PATTERNS.items() if fn(t)]  # type: ignore[operator]
