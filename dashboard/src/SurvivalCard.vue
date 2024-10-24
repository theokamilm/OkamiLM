<template>
  <div class="survival-card" :class="verdictClass">
    <div class="card-header">
      <span class="hunt-id">{{ report.hunt_id }}</span>
      <span class="verdict-badge">{{ report.verdict }}</span>
    </div>
    <div class="token-addr">{{ report.token_address }}</div>
    <div class="score-row">
      <span class="score-label">SURVIVAL SCORE</span>
      <span class="score-value">{{ report.survival_score.toFixed(1) }}</span>
    </div>
    <div class="metrics-grid">
      <div v-for="(val, key) in report.metrics" :key="key" class="metric-item">
        <span class="metric-label">{{ formatKey(key) }}</span>
        <div class="metric-bar">
          <div class="metric-fill" :style="{ width: val + '%' }" />
        </div>
        <span class="metric-val">{{ val.toFixed(0) }}</span>
      </div>
    </div>
    <ul v-if="report.risk_flags.length" class="flag-list">
      <li v-for="(f, i) in report.risk_flags" :key="i" class="flag-item">{{ f }}</li>
    </ul>
    <ul class="signal-list">
      <li v-for="(line, i) in report.signals" :key="i">{{ line }}</li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import type { SurvivalReport } from "./types";

const props = defineProps<{ report: SurvivalReport }>();

const verdictClass = computed(() => ({
  "v-apex":    props.report.verdict === "APEX",
  "v-hunter":  props.report.verdict === "HUNTER",
  "v-stalker": props.report.verdict === "STALKER",
  "v-stray":   props.report.verdict === "STRAY",
  "v-wounded": props.report.verdict === "WOUNDED",
  "v-ghost":   props.report.verdict === "GHOST",
}));

function formatKey(k: string): string {
  return k.replace(/_/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
}
</script>

<style scoped>
.survival-card {
  background: #060810;
  border: 1px solid #161820;
  border-radius: 8px;
  padding: 18px;
  font-family: "JetBrains Mono", monospace;
  color: #c8d0e8;
}
.card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
.hunt-id { font-size: 1rem; font-weight: 700; letter-spacing: 2px; }
.verdict-badge { padding: 2px 10px; border-radius: 4px; font-size: 0.72rem; font-weight: 700; }
.token-addr { font-size: 0.68rem; color: #555870; margin-bottom: 12px; word-break: break-all; }
.score-row { display: flex; align-items: baseline; gap: 12px; margin-bottom: 14px; }
.score-label { font-size: 0.65rem; color: #555870; }
.score-value { font-size: 2rem; font-weight: 700; }
.metrics-grid { display: flex; flex-direction: column; gap: 5px; margin-bottom: 10px; }
.metric-item { display: grid; grid-template-columns: 140px 1fr 34px; align-items: center; gap: 8px; }
.metric-label { font-size: 0.63rem; color: #9098b8; }
.metric-bar { height: 3px; background: #161820; border-radius: 2px; overflow: hidden; }
.metric-fill { height: 100%; background: currentColor; opacity: 0.65; }
.metric-val { font-size: 0.68rem; text-align: right; }
.flag-list { list-style: none; padding: 0; margin: 0 0 8px; }
.flag-item { font-size: 0.63rem; color: #f87171; padding: 2px 0; border-top: 1px solid #161820; }
.signal-list { list-style: none; padding: 0; margin: 0; font-size: 0.62rem; color: #9098b8; }
.signal-list li { padding: 2px 0; border-top: 1px solid #161820; }
.v-apex    { border-color: #a78bfa; color: #a78bfa; }
.v-hunter  { border-color: #34d399; color: #34d399; }
.v-stalker { border-color: #60a5fa; color: #60a5fa; }
.v-stray   { border-color: #fbbf24; color: #fbbf24; }
.v-wounded { border-color: #f87171; color: #f87171; }
.v-ghost   { border-color: #2d2f3d; color: #3d3f50; }
</style>
