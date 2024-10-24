<template>
  <div class="app">
    <header class="app-header">
      <h1>OKAMI LM</h1>
      <p class="tagline">Token Survival Intelligence — Rug Resistance, Pack Loyalty, Liquidity Runway</p>
    </header>

    <main class="main">
      <form class="scan-form" @submit.prevent="scan">
        <input
          v-model="tokenAddress"
          class="token-input"
          placeholder="Enter token address..."
          required
        />
        <button type="submit" class="scan-btn" :disabled="loading">
          {{ loading ? "HUNTING..." : "ANALYZE" }}
        </button>
      </form>

      <div v-if="error" class="error-box">{{ error }}</div>

      <div v-if="reports.length" class="reports-grid">
        <SurvivalCard v-for="r in reports" :key="r.hunt_id" :report="r" />
      </div>

      <div v-if="!reports.length && !loading" class="empty-state">
        Enter a token address to run survival analysis.
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";
import SurvivalCard from "./SurvivalCard.vue";
import type { SurvivalReport, TokenProfile } from "./types";

const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

const tokenAddress = ref("");
const reports = ref<SurvivalReport[]>([]);
const loading = ref(false);
const error = ref("");

async function scan(): Promise<void> {
  loading.value = true;
  error.value = "";
  const profile: TokenProfile = {
    token_address:       tokenAddress.value,
    lp_locked_pct:       78.0,
    top10_holder_pct:    26.0,
    dev_sell_events_7d:  0,
    liquidity_change_7d: 6.0,
    holder_retention_7d: 0.83,
    contract_renounced:  1,
    mint_disabled:       1,
    age_days:            28,
    community_growth_7d: 10.0,
    sell_wall_ratio:     0.24,
    social_sentiment:    0.72,
  };
  try {
    const res = await fetch(`${API_URL}/analyze`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(profile),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const report: SurvivalReport = await res.json();
    reports.value = [report, ...reports.value.slice(0, 11)];
  } catch (e) {
    error.value = (e as Error).message;
  } finally {
    loading.value = false;
  }
}
</script>

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #03040c; color: #c8d0e8; font-family: "JetBrains Mono", monospace; min-height: 100vh; }
</style>

<style scoped>
.app { max-width: 1200px; margin: 0 auto; padding: 24px 16px; }
.app-header { text-align: center; margin-bottom: 32px; }
.app-header h1 { font-size: 2.2rem; font-weight: 700; letter-spacing: 5px; color: #a78bfa; }
.tagline { font-size: 0.72rem; color: #555870; margin-top: 6px; }
.scan-form { display: flex; gap: 12px; margin-bottom: 24px; }
.token-input { flex: 1; padding: 10px 14px; background: #060810; border: 1px solid #161820; border-radius: 6px; color: #c8d0e8; font-size: 0.85rem; font-family: inherit; }
.token-input:focus { outline: none; border-color: #a78bfa; }
.scan-btn { padding: 10px 24px; background: #a78bfa; border: none; border-radius: 6px; color: #060810; font-weight: 700; font-family: inherit; cursor: pointer; letter-spacing: 1px; }
.scan-btn:disabled { opacity: 0.5; cursor: not-allowed; }
.error-box { background: #161820; border: 1px solid #f87171; color: #f87171; padding: 10px 14px; border-radius: 6px; margin-bottom: 16px; font-size: 0.8rem; }
.reports-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(360px, 1fr)); gap: 16px; }
.empty-state { text-align: center; color: #2d2f3d; font-size: 0.8rem; padding: 60px 0; }
</style>
