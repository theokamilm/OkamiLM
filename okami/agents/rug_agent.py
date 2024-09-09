from __future__ import annotations
from ..models import TokenProfile


class RugAgent:
    """Rug resistance scoring — LP lock, mint authority, contract renouncement."""

    def score(self, t: TokenProfile) -> float:
        s = 30.0

        # LP lock percentage
        if t.lp_locked_pct >= 90:
            s += 35
        elif t.lp_locked_pct >= 70:
            s += 22
        elif t.lp_locked_pct >= 40:
            s += 10
        elif t.lp_locked_pct < 10:
            s -= 20   # almost nothing locked — instant exit possible

        # mint authority disabled
        if t.mint_disabled:
            s += 15   # supply cannot be inflated
        else:
            s -= 10   # dev can mint more tokens

        # contract renounced
        if t.contract_renounced:
            s += 15   # ownership given up
        else:
            s -= 5

        return max(0.0, min(100.0, s))

    def rug_flags(self, t: TokenProfile) -> list[str]:
        flags: list[str] = []
        if t.lp_locked_pct < 20:
            flags.append(f"[WARN] LP lock {t.lp_locked_pct:.0f}% — rug exit window open")
        if not t.mint_disabled:
            flags.append("[WARN] Mint authority active — supply inflation risk")
        if not t.contract_renounced:
            flags.append("[WARN] Contract not renounced — dev retains control")
        return flags
