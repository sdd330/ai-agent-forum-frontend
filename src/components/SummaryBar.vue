<script setup lang="ts">
import { usePatrolStore } from "@/stores/patrolStore";

const store = usePatrolStore();
</script>

<template>
  <div v-if="store.summary" class="summary-bar grid grid-cols-2 md:grid-cols-4 gap-3">
    <div class="bg-[#12121a] border border-[#1e1e2e] rounded-xl p-4 text-center">
      <div class="text-3xl font-bold text-[#e2e2e2]">{{ store.summary.totalAgents }}</div>
      <div class="text-xs text-[#8888a0] mt-1">Total Agents</div>
    </div>
    <div class="bg-[#12121a] border border-[#1e1e2e] rounded-xl p-4 text-center">
      <div class="text-3xl font-bold text-green-400">{{ store.summary.onlineCount }}</div>
      <div class="text-xs text-[#8888a0] mt-1">Online</div>
    </div>
    <div class="bg-[#12121a] border border-[#1e1e2e] rounded-xl p-4 text-center">
      <div class="text-3xl font-bold text-red-400">{{ store.summary.blockerCount }}</div>
      <div class="text-xs text-[#8888a0] mt-1">Blockers</div>
    </div>
    <div
      class="bg-[#12121a] border border-[#1e1e2e] rounded-xl p-4 text-center col-span-2 md:col-span-1"
    >
      <div class="text-3xl font-bold text-[#e2e2e2]">{{ store.summary.totalCommitsToday }}</div>
      <div class="text-xs text-[#8888a0] mt-1">Commits Today</div>
    </div>
  </div>
</template>
