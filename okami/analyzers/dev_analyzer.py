from __future__ import annotations
from ..models import TokenProfile


class DevAnalyzer:
    """Dev integrity scoring — sell behavior, token age, and contract commitment."""

    def score(self, t: TokenProfile) -> float:
        s = 45.0

        # dev sell events — the most direct rug signal
        if t.dev_sell_events_7d == 0:
            s += 25   # dev hasn't sold anything
        elif t.dev_sell_events_7d <= 2:
            s += 8    # minor activity, acceptable
        elif t.dev_sell_events_7d <= 5:
            s -= 15
        else:
            s -= 30   # dev dumping consistently

        # token age — survived longer = more credibility
        if t.age_days >= 90:
            s += 15
        elif t.age_days >= 30:
            s += 8
        elif t.age_days < 3:
            s -= 10   # brand new, unproven

        return max(0.0, min(100.0, s))

    def dev_flags(self, t: TokenProfile) -> list[str]:
        flags: list[str] = []
        if t.dev_sell_events_7d >= 5:
            flags.append(f"[WARN] Dev sold {t.dev_sell_events_7d}x in 7d — distribution pattern")
        elif t.dev_sell_events_7d >= 3:
            flags.append(f"[WARN] Dev sell activity elevated ({t.dev_sell_events_7d} events)")
        return flags
