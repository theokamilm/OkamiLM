from __future__ import annotations
import hashlib
from .models import TokenProfile, OkamiVerdict, OkamiMetrics, SurvivalReport
from .agents.rug_agent import RugAgent
from .agents.pack_agent import PackAgent
from .analyzers.liquidity_runway import LiquidityRunway
from .analyzers.dev_analyzer import DevAnalyzer
from .analyzers.survival_analyzer import SurvivalAnalyzer


class OkamiEngine:
    def __init__(self, api_key: str | None = None) -> None:
        self._rug      = RugAgent()
        self._pack     = PackAgent(api_key)
        self._runway   = LiquidityRunway()
        self._dev      = DevAnalyzer()
        self._survival = SurvivalAnalyzer()

    def analyze(self, t: TokenProfile) -> SurvivalReport:
        rug      = self._rug.score(t)
        pack     = self._pack.score(t)
        runway   = self._runway.score(t)
        dev      = self._dev.score(t)
        survival = self._survival.score(t)

        metrics = OkamiMetrics(
            rug_resistance  = rug,
            pack_loyalty    = pack,
            liquidity_runway= runway,
            dev_integrity   = dev,
            survival_pulse  = survival,
        )

        score = round(
            rug      * 0.25 +
            pack     * 0.25 +
            runway   * 0.20 +
            dev      * 0.20 +
            survival * 0.10,
            2,
        )

        verdict    = self._verdict(score)
        hunt_id    = self._hunt_id(t.token_address)
        risk_flags = (
            self._rug.rug_flags(t) +
            self._runway.runway_flags(t) +
            self._dev.dev_flags(t)
        )
        signals = self._build_signals(t, metrics, verdict, hunt_id)

        return SurvivalReport(
            hunt_id       = hunt_id,
            token_address = t.token_address,
            verdict       = verdict,
            survival_score= score,
            risk_flags    = risk_flags,
            metrics       = metrics,
            signals       = signals,
        )

    @staticmethod
    def _verdict(score: float) -> OkamiVerdict:
        if score >= 90: return OkamiVerdict.APEX
        if score >= 75: return OkamiVerdict.HUNTER
        if score >= 60: return OkamiVerdict.STALKER
        if score >= 40: return OkamiVerdict.STRAY
        if score >= 20: return OkamiVerdict.WOUNDED
        return OkamiVerdict.GHOST

    @staticmethod
    def _hunt_id(address: str) -> str:
        return hashlib.sha256(address.encode()).hexdigest()[:8].upper()

    def _build_signals(
        self,
        t: TokenProfile,
        m: OkamiMetrics,
        verdict: OkamiVerdict,
        hunt_id: str,
    ) -> list[str]:
        lines = [f"[OKAMI-ID: {hunt_id}]"]

        lp_status = "LOCKED" if t.lp_locked_pct >= 70 else "EXPOSED"
        lines.append(
            f"[RUG] LP {lp_status} {t.lp_locked_pct:.0f}% | "
            f"Mint: {'OFF' if t.mint_disabled else 'ON'} | "
            f"Renounced: {'YES' if t.contract_renounced else 'NO'}"
        )

        active = self._survival.active_patterns(t)
        if active:
            lines.append(f"[PACK] Survival patterns: {', '.join(active)}")

        if t.dev_sell_events_7d == 0:
            lines.append("[DEV] Clean — no sell events in 7d")
        else:
            lines.append(f"[DEV] {t.dev_sell_events_7d} sell events in 7d")

        score = m.rug_resistance*0.25 + m.pack_loyalty*0.25 + m.liquidity_runway*0.20 + m.dev_integrity*0.20 + m.survival_pulse*0.10
        lines.append(f"[VERDICT] {verdict.value} — {score:.1f}")
        return lines
