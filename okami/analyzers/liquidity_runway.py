from __future__ import annotations
from ..models import TokenProfile


class LiquidityRunway:
    """Liquidity runway scoring — LP drain rate, sell wall pressure, depth trend."""

    def score(self, t: TokenProfile) -> float:
        s = 45.0

        # LP change over 7d — draining is a death spiral signal
        if t.liquidity_change_7d >= 10:
            s += 25   # LP growing — healthy
        elif t.liquidity_change_7d >= 0:
            s += 10   # stable
        elif t.liquidity_change_7d >= -15:
            s -= 10   # slow drain
        elif t.liquidity_change_7d < -30:
            s -= 30   # rapid drain — emergency

        # sell wall ratio — large sells queued up
        if t.sell_wall_ratio >= 0.65:
            s -= 20
        elif t.sell_wall_ratio <= 0.25:
            s += 10

        return max(0.0, min(100.0, s))

    def runway_flags(self, t: TokenProfile) -> list[str]:
        flags: list[str] = []
        if t.liquidity_change_7d < -30:
            flags.append(f"[WARN] LP drained {abs(t.liquidity_change_7d):.0f}% in 7d — exit in progress")
        if t.sell_wall_ratio >= 0.65:
            flags.append(f"[WARN] Sell wall ratio {t.sell_wall_ratio:.0%} — distribution detected")
        return flags
