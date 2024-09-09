from __future__ import annotations
import os
from ..models import TokenProfile

_STRONG_TOKENS = {"BONK", "WIF", "POPCAT", "MEW", "MYRO"}
_DEAD_TOKENS   = {"RUG", "SCAM", "HONEYPOT", "DUMP", "EXIT"}

_PACK_PROMPT = """\
You are OkamiLM, a Solana token survival intelligence model.
Given token data below, return ONLY a JSON object:
  - "label": one of "loyal", "neutral", "leaving"
  - "reason": one sentence (max 12 words)

Token data:
- Holder retention 7d: {ret:.0%}
- Top 10 holder %: {top10:.1f}%
- Community growth 7d: {growth:+.1f}%
- Social sentiment: {sent:.2f}
- Sell wall ratio: {sw:.0%}
- Age: {age} days

Respond ONLY with JSON."""


class PackAgent:
    """Pack loyalty scoring — holder retention, concentration, and community growth."""

    def __init__(self, api_key: str | None = None) -> None:
        self._key = api_key or os.getenv("ANTHROPIC_API_KEY", "")

    def score(self, t: TokenProfile) -> float:
        ticker = t.token_address.upper()
        if any(w in ticker for w in _STRONG_TOKENS):
            base = 78.0
        elif any(w in ticker for w in _DEAD_TOKENS):
            base = 12.0
        else:
            base = self._heuristic(t)

        if self._key:
            try:
                base = self._claude_score(t, base)
            except Exception:
                pass
        return max(0.0, min(100.0, base))

    def _heuristic(self, t: TokenProfile) -> float:
        s = 40.0

        # holder retention — are people staying?
        if t.holder_retention_7d >= 0.85:
            s += 25
        elif t.holder_retention_7d >= 0.70:
            s += 12
        elif t.holder_retention_7d < 0.50:
            s -= 20   # more than half the holders left

        # top 10 concentration — high = whale manipulation risk
        if t.top10_holder_pct >= 60:
            s -= 15   # too concentrated
        elif t.top10_holder_pct <= 25:
            s += 10   # well distributed

        # community growth
        if t.community_growth_7d >= 15:
            s += 10
        elif t.community_growth_7d < -10:
            s -= 15

        return s

    def _claude_score(self, t: TokenProfile, fallback: float) -> float:
        import anthropic, json
        client = anthropic.Anthropic(api_key=self._key)
        prompt = _PACK_PROMPT.format(
            ret=t.holder_retention_7d, top10=t.top10_holder_pct,
            growth=t.community_growth_7d, sent=t.social_sentiment,
            sw=t.sell_wall_ratio, age=t.age_days,
        )
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=80,
            messages=[{"role": "user", "content": prompt}],
        )
        data = json.loads(msg.content[0].text)
        label = data.get("label", "neutral")
        if label == "loyal":
            return min(100.0, fallback + 15)
        if label == "leaving":
            return max(0.0, fallback - 15)
        return fallback
