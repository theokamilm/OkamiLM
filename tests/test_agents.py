import pytest
from okami.models import TokenProfile
from okami.agents.rug_agent import RugAgent
from okami.agents.pack_agent import PackAgent


def profile(**kw) -> TokenProfile:
    d = dict(
        token_address="AgentCA",
        lp_locked_pct=75.0, top10_holder_pct=28.0,
        dev_sell_events_7d=0, liquidity_change_7d=5.0,
        holder_retention_7d=0.82, contract_renounced=1,
        mint_disabled=1, age_days=25,
        community_growth_7d=8.0, sell_wall_ratio=0.25,
        social_sentiment=0.70,
    )
    d.update(kw)
    return TokenProfile(**d)


class TestRugAgent:
    def setup_method(self): self.a = RugAgent()

    def test_returns_float(self):       assert isinstance(self.a.score(profile()), float)
    def test_range(self):               assert 0.0 <= self.a.score(profile()) <= 100.0

    def test_high_lp_lock_boosts(self):
        low  = self.a.score(profile(lp_locked_pct=5.0))
        high = self.a.score(profile(lp_locked_pct=95.0))
        assert high > low

    def test_mint_disabled_boosts(self):
        on  = self.a.score(profile(mint_disabled=0))
        off = self.a.score(profile(mint_disabled=1))
        assert off > on

    def test_renounced_boosts(self):
        no  = self.a.score(profile(contract_renounced=0))
        yes = self.a.score(profile(contract_renounced=1))
        assert yes > no

    def test_no_lp_lock_penalized(self):
        v = self.a.score(profile(lp_locked_pct=2.0, mint_disabled=0, contract_renounced=0))
        assert v < 20

    def test_flags_low_lp(self):
        flags = self.a.rug_flags(profile(lp_locked_pct=10.0))
        assert any("LP" in f for f in flags)

    def test_flags_mint_active(self):
        flags = self.a.rug_flags(profile(mint_disabled=0))
        assert any("Mint" in f or "mint" in f.lower() for f in flags)

    def test_flags_not_renounced(self):
        flags = self.a.rug_flags(profile(contract_renounced=0))
        assert any("renounced" in f.lower() for f in flags)

    def test_flags_clean_empty(self):
        flags = self.a.rug_flags(profile(lp_locked_pct=90.0, mint_disabled=1, contract_renounced=1))
        assert len(flags) == 0


class TestPackAgent:
    def setup_method(self): self.a = PackAgent(api_key=None)

    def test_returns_float(self):       assert isinstance(self.a.score(profile()), float)
    def test_range(self):               assert 0.0 <= self.a.score(profile()) <= 100.0

    def test_high_retention_boosts(self):
        low  = self.a.score(profile(holder_retention_7d=0.30))
        high = self.a.score(profile(holder_retention_7d=0.92))
        assert high > low

    def test_low_retention_penalized(self):
        v = self.a.score(profile(holder_retention_7d=0.25, community_growth_7d=-20.0))
        assert v < 30

    def test_high_concentration_penalized(self):
        low  = self.a.score(profile(top10_holder_pct=75.0))
        high = self.a.score(profile(top10_holder_pct=20.0))
        assert high > low

    def test_community_growth_boosts(self):
        shrink = self.a.score(profile(community_growth_7d=-15.0))
        grow   = self.a.score(profile(community_growth_7d=20.0))
        assert grow > shrink
