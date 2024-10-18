export interface TokenProfile {
  token_address: string;
  lp_locked_pct: number;
  top10_holder_pct: number;
  dev_sell_events_7d: number;
  liquidity_change_7d: number;
  holder_retention_7d: number;
  contract_renounced: number;
  mint_disabled: number;
  age_days: number;
  community_growth_7d: number;
  sell_wall_ratio: number;
  social_sentiment: number;
}

export type OkamiVerdict =
  | "APEX"
  | "HUNTER"
  | "STALKER"
  | "STRAY"
  | "WOUNDED"
  | "GHOST";

export interface OkamiMetrics {
  rug_resistance: number;
  pack_loyalty: number;
  liquidity_runway: number;
  dev_integrity: number;
  survival_pulse: number;
}

export interface SurvivalReport {
  hunt_id: string;
  token_address: string;
  verdict: OkamiVerdict;
  survival_score: number;
  risk_flags: string[];
  metrics: OkamiMetrics;
  signals: string[];
  timestamp: number;
}
