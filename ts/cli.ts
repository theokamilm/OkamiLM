#!/usr/bin/env node
import { TokenProfile, SurvivalReport } from "./types";

const API_URL = process.env.OKAMI_API_URL ?? "http://localhost:8000";

async function analyze(profile: TokenProfile): Promise<SurvivalReport> {
  const res = await fetch(`${API_URL}/analyze`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(profile),
  });
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  return res.json() as Promise<SurvivalReport>;
}

function printReport(r: SurvivalReport): void {
  const bar = "═".repeat(56);
  console.log(`\n╔${bar}╗`);
  console.log(`║  OKAMI LM — SURVIVAL ANALYSIS${" ".repeat(26)}║`);
  console.log(`╠${bar}╣`);
  console.log(`║  HUNT-ID : ${r.hunt_id.padEnd(44)}║`);
  console.log(`║  TOKEN   : ${r.token_address.slice(0, 44).padEnd(44)}║`);
  console.log(`║  VERDICT : ${r.verdict.padEnd(44)}║`);
  console.log(`║  SCORE   : ${r.survival_score.toFixed(1).padEnd(44)}║`);
  console.log(`╠${bar}╣`);
  console.log(`║  METRICS${" ".repeat(47)}║`);
  const m = r.metrics;
  const pad = (label: string, val: number) =>
    `║  ${label.padEnd(20)}: ${val.toFixed(1).padEnd(33)}║`;
  console.log(pad("Rug Resistance", m.rug_resistance));
  console.log(pad("Pack Loyalty", m.pack_loyalty));
  console.log(pad("Liquidity Runway", m.liquidity_runway));
  console.log(pad("Dev Integrity", m.dev_integrity));
  console.log(pad("Survival Pulse", m.survival_pulse));
  if (r.risk_flags.length) {
    console.log(`╠${bar}╣`);
    console.log(`║  RISK FLAGS${" ".repeat(44)}║`);
    for (const f of r.risk_flags) console.log(`║    ${f.slice(0, 52).padEnd(52)}║`);
  }
  console.log(`╠${bar}╣`);
  console.log(`║  SIGNALS${" ".repeat(47)}║`);
  for (const line of r.signals) {
    const chunks: string[] = [];
    let s = line;
    while (s.length > 44) { chunks.push(s.slice(0, 44)); s = s.slice(44); }
    chunks.push(s);
    for (const c of chunks) console.log(`║    ${c.padEnd(52)}║`);
  }
  console.log(`╚${bar}╝\n`);
}

async function main(): Promise<void> {
  const sample: TokenProfile = {
    token_address:       process.argv[2] ?? "DEMO_TOKEN",
    lp_locked_pct:       80.0,
    top10_holder_pct:    24.0,
    dev_sell_events_7d:  0,
    liquidity_change_7d: 8.0,
    holder_retention_7d: 0.85,
    contract_renounced:  1,
    mint_disabled:       1,
    age_days:            32,
    community_growth_7d: 12.0,
    sell_wall_ratio:     0.22,
    social_sentiment:    0.75,
  };

  try {
    console.log("Running OkamiLM survival analysis...");
    const report = await analyze(sample);
    printReport(report);
  } catch (err) {
    console.error("Error:", (err as Error).message);
    process.exit(1);
  }
}

main();
