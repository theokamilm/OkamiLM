import pytest
from okami.models import TokenProfile
from okami.analyzers.liquidity_runway import LiquidityRunway
from okami.analyzers.dev_analyzer import DevAnalyzer
from okami.analyzers.survival_analyzer import SurvivalAnalyzer, _SURVIVAL_PATTERNS


def profile(**kw) -> TokenProfile:
    d = dict(
        token_address="AnalyzerCA",
        lp_locked_pct=75.0, top10_holder_pct=28.0,
        dev_sell_events_7d=0, liquidity_change_7d=5.0,
        holder_retention_7d=0.82, contract_renounced=1,
        mint_disabled=1, age_days=25,
        community_growth_7d=8.0, sell_wall_ratio=0.25,
        social_sentiment=0.70,
    )
    d.update(kw)
    return TokenProfile(**d)


class TestLiquidityRunway:
    def setup_method(self): self.a = LiquidityRunway()

    def test_returns_float(self):   assert isinstance(self.a.score(profile()), float)
    def test_range(self):           assert 0.0 <= self.a.score(profile()) <= 100.0

    def test_growing_lp_boosts(self):
        drain = self.a.score(profile(liquidity_change_7d=-35.0))
        grow  = self.a.score(profile(liquidity_change_7d=20.0))
        assert grow > drain

    def test_rapid_drain_penalized(self):
        v = self.a.score(profile(liquidity_change_7d=-40.0, sell_wall_ratio=0.80))
        assert v < 20

    def test_sell_wall_penalized(self):
        low  = self.a.score(profile(sell_wall_ratio=0.80))
        high = self.a.score(profile(sell_wall_ratio=0.15))
        assert high > low

    def test_flags_drain(self):
        flags = self.a.runway_flags(profile(liquidity_change_7d=-35.0))
        assert any("LP" in f or "drained" in f.lower() for f in flags)

    def test_flags_sell_wall(self):
        flags = self.a.runway_flags(profile(sell_wall_ratio=0.70))
        assert any("Sell" in f or "wall" in f.lower() for f in flags)

    def test_flags_clean_empty(self):
        flags = self.a.runway_flags(profile(liquidity_change_7d=10.0, sell_wall_ratio=0.20))
        assert len(flags) == 0


class TestDevAnalyzer:
    def setup_method(self): self.a = DevAnalyzer()

    def test_returns_float(self):   assert isinstance(self.a.score(profile()), float)
    def test_range(self):           assert 0.0 <= self.a.score(profile()) <= 100.0

    def test_no_sells_boosts(self):
        dirty = self.a.score(profile(dev_sell_events_7d=8))
        clean = self.a.score(profile(dev_sell_events_7d=0))
        assert clean > dirty

    def test_heavy_selling_penalized(self):
        v = self.a.score(profile(dev_sell_events_7d=10, age_days=5))
        assert v < 20

    def test_old_token_boosts(self):
        new = self.a.score(profile(age_days=2))
        old = self.a.score(profile(age_days=120))
        assert old > new

    def test_flags_dev_sell(self):
        flags = self.a.dev_flags(profile(dev_sell_events_7d=6))
        assert any("Dev" in f or "dev" in f.lower() for f in flags)

    def test_flags_clean_empty(self):
        flags = self.a.dev_flags(profile(dev_sell_events_7d=0))
        assert len(flags) == 0


class TestSurvivalAnalyzer:
    def setup_method(self): self.a = SurvivalAnalyzer()

    def test_returns_float(self):       assert isinstance(self.a.score(profile()), float)
    def test_range(self):               assert 0.0 <= self.a.score(profile()) <= 100.0
    def test_10_patterns_defined(self): assert len(_SURVIVAL_PATTERNS) == 10

    def test_all_patterns_pass(self):
        v = self.a.score(profile(
            lp_locked_pct=80.0, mint_disabled=1, contract_renounced=1,
            dev_sell_events_7d=0, holder_retention_7d=0.88,
            liquidity_change_7d=10.0, top10_holder_pct=22.0,
            community_growth_7d=15.0, sell_wall_ratio=0.20,
            age_days=35,
        ))
        assert v >= 90

    def test_all_patterns_fail(self):
        v = self.a.score(profile(
            lp_locked_pct=5.0, mint_disabled=0, contract_renounced=0,
            dev_sell_events_7d=10, holder_retention_7d=0.20,
            liquidity_change_7d=-40.0, top10_holder_pct=75.0,
            community_growth_7d=-25.0, sell_wall_ratio=0.90,
            age_days=1,
        ))
        assert v <= 10

    def test_active_patterns_list(self):    assert isinstance(self.a.active_patterns(profile()), list)

    def test_lp_locked_pattern(self):
        p = self.a.active_patterns(profile(lp_locked_pct=80.0))
        assert "lp_locked" in p

    def test_lp_not_locked_no_pattern(self):
        p = self.a.active_patterns(profile(lp_locked_pct=30.0))
        assert "lp_locked" not in p

    def test_score_per_pattern(self):
        none = self.a.score(profile(
            lp_locked_pct=5.0, mint_disabled=0, contract_renounced=0,
            dev_sell_events_7d=10, holder_retention_7d=0.20,
            liquidity_change_7d=-40.0, top10_holder_pct=75.0,
            community_growth_7d=-25.0, sell_wall_ratio=0.90, age_days=1,
        ))
        one = self.a.score(profile(
            lp_locked_pct=80.0, mint_disabled=0, contract_renounced=0,
            dev_sell_events_7d=10, holder_retention_7d=0.20,
            liquidity_change_7d=-40.0, top10_holder_pct=75.0,
            community_growth_7d=-25.0, sell_wall_ratio=0.90, age_days=1,
        ))
        assert one > none
