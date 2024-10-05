import pytest
import time
from okami.models import TokenProfile, OkamiVerdict
from okami.engine import OkamiEngine


def profile(**kw) -> TokenProfile:
    d = dict(
        token_address="EngineCA01",
        lp_locked_pct=75.0, top10_holder_pct=28.0,
        dev_sell_events_7d=0, liquidity_change_7d=5.0,
        holder_retention_7d=0.82, contract_renounced=1,
        mint_disabled=1, age_days=25,
        community_growth_7d=8.0, sell_wall_ratio=0.25,
        social_sentiment=0.70,
    )
    d.update(kw)
    return TokenProfile(**d)


@pytest.fixture
def engine():
    return OkamiEngine(api_key=None)


def test_analyze_returns_report(engine):        assert engine.analyze(profile()) is not None
def test_report_verdict_type(engine):           assert isinstance(engine.analyze(profile()).verdict, OkamiVerdict)
def test_report_hunt_id_8chars(engine):         assert len(engine.analyze(profile()).hunt_id) == 8
def test_report_hunt_id_uppercase(engine):      r = engine.analyze(profile()); assert r.hunt_id == r.hunt_id.upper()
def test_report_score_range(engine):            r = engine.analyze(profile()); assert 0.0 <= r.survival_score <= 100.0
def test_report_signals_not_empty(engine):      assert len(engine.analyze(profile()).signals) > 0
def test_report_has_verdict_signal(engine):     assert any("VERDICT" in l for l in engine.analyze(profile()).signals)
def test_report_contract_preserved(engine):
    r = engine.analyze(profile(token_address="UNIQUEOKA"))
    assert r.token_address == "UNIQUEOKA"

def test_report_timestamp_set(engine):
    r = engine.analyze(profile())
    assert r.timestamp >= time.time() - 2

def test_ghost_for_dead_token(engine):
    r = engine.analyze(profile(
        lp_locked_pct=0.0, top10_holder_pct=80.0,
        dev_sell_events_7d=10, liquidity_change_7d=-50.0,
        holder_retention_7d=0.20, contract_renounced=0,
        mint_disabled=0, age_days=2,
        community_growth_7d=-30.0, sell_wall_ratio=0.90,
        social_sentiment=0.05,
    ))
    assert r.verdict in (OkamiVerdict.GHOST, OkamiVerdict.WOUNDED)

def test_apex_for_strong_token(engine):
    r = engine.analyze(profile(
        lp_locked_pct=95.0, top10_holder_pct=18.0,
        dev_sell_events_7d=0, liquidity_change_7d=25.0,
        holder_retention_7d=0.92, contract_renounced=1,
        mint_disabled=1, age_days=120,
        community_growth_7d=20.0, sell_wall_ratio=0.15,
        social_sentiment=0.90,
    ))
    assert r.verdict in (OkamiVerdict.APEX, OkamiVerdict.HUNTER, OkamiVerdict.STALKER)

def test_different_tokens_different_ids(engine):
    r1 = engine.analyze(profile(token_address="AAA"))
    r2 = engine.analyze(profile(token_address="BBB"))
    assert r1.hunt_id != r2.hunt_id

def test_metrics_all_in_range(engine):
    m = engine.analyze(profile()).metrics
    for v in [m.rug_resistance, m.pack_loyalty, m.liquidity_runway, m.dev_integrity, m.survival_pulse]:
        assert 0.0 <= v <= 100.0

def test_rug_warn_in_flags(engine):
    r = engine.analyze(profile(lp_locked_pct=5.0, mint_disabled=0, contract_renounced=0))
    assert any("WARN" in f for f in r.risk_flags)

def test_dev_sell_warn_in_flags(engine):
    r = engine.analyze(profile(dev_sell_events_7d=7))
    assert any("WARN" in f for f in r.risk_flags)

def test_lp_drain_warn_in_flags(engine):
    r = engine.analyze(profile(liquidity_change_7d=-40.0))
    assert any("WARN" in f for f in r.risk_flags)

def test_clean_profile_no_flags(engine):
    r = engine.analyze(profile(
        lp_locked_pct=90.0, mint_disabled=1, contract_renounced=1,
        dev_sell_events_7d=0, liquidity_change_7d=10.0, sell_wall_ratio=0.20,
    ))
    assert len(r.risk_flags) == 0
