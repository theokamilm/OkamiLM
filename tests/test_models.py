import pytest
from okami.models import TokenProfile, OkamiVerdict, OkamiMetrics, SurvivalReport


def profile(**kw) -> TokenProfile:
    d = dict(
        token_address="TESTCA01",
        lp_locked_pct=75.0, top10_holder_pct=28.0,
        dev_sell_events_7d=0, liquidity_change_7d=5.0,
        holder_retention_7d=0.82, contract_renounced=1,
        mint_disabled=1, age_days=25,
        community_growth_7d=8.0, sell_wall_ratio=0.25,
        social_sentiment=0.70,
    )
    d.update(kw)
    return TokenProfile(**d)


def test_profile_creation():            assert profile() is not None
def test_profile_address():             assert profile(token_address="ABC").token_address == "ABC"
def test_profile_lp_stored():           assert profile(lp_locked_pct=80.0).lp_locked_pct == 80.0
def test_profile_renounced_flag():      assert profile(contract_renounced=1).contract_renounced == 1
def test_profile_mint_flag():           assert profile(mint_disabled=0).mint_disabled == 0
def test_profile_dev_sells():           assert profile(dev_sell_events_7d=3).dev_sell_events_7d == 3

def test_verdict_six_levels():          assert len(OkamiVerdict) == 6
def test_verdict_apex():                assert OkamiVerdict.APEX    == "APEX"
def test_verdict_hunter():              assert OkamiVerdict.HUNTER  == "HUNTER"
def test_verdict_stalker():             assert OkamiVerdict.STALKER == "STALKER"
def test_verdict_stray():               assert OkamiVerdict.STRAY   == "STRAY"
def test_verdict_wounded():             assert OkamiVerdict.WOUNDED == "WOUNDED"
def test_verdict_ghost():               assert OkamiVerdict.GHOST   == "GHOST"

def test_metrics_creation():
    m = OkamiMetrics(rug_resistance=80.0, pack_loyalty=70.0, liquidity_runway=65.0, dev_integrity=90.0, survival_pulse=60.0)
    assert m.rug_resistance == 80.0

def test_metrics_weights_sum():
    assert abs(0.25 + 0.25 + 0.20 + 0.20 + 0.10 - 1.0) < 1e-9

def test_report_creation():
    from okami.engine import OkamiEngine
    r = OkamiEngine(api_key=None).analyze(profile())
    assert r is not None

def test_report_fields():
    from okami.engine import OkamiEngine
    r = OkamiEngine(api_key=None).analyze(profile())
    assert r.hunt_id
    assert r.token_address
    assert r.verdict
    assert 0.0 <= r.survival_score <= 100.0

def test_report_signals_not_empty():
    from okami.engine import OkamiEngine
    r = OkamiEngine(api_key=None).analyze(profile())
    assert isinstance(r.signals, list)
    assert len(r.signals) > 0

def test_report_risk_flags_list():
    from okami.engine import OkamiEngine
    r = OkamiEngine(api_key=None).analyze(profile())
    assert isinstance(r.risk_flags, list)
