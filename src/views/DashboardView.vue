<script setup lang="ts">
import { ref, onMounted, onUnmounted } from "vue";
import { usePatrolStore } from "@/stores/patrolStore";
import { fetchPatrolData } from "@/api/patrol";
import AgentCard from "@/components/AgentCard.vue";
import SummaryBar from "@/components/SummaryBar.vue";

const store = usePatrolStore();
const lastUpdate = ref<string | null>(null);
let timer: number | null = null;

async function load() {
  try {
    const data = await fetchPatrolData();
    store.patrolData = data;
    store.error = null;
    lastUpdate.value = new Date().toLocaleTimeString("zh-CN", {
      hour: "2-digit",
      minute: "2-digit",
      second: "2-digit",
    });
  } catch (e: any) {
    store.error = e.message;
  }
}

onMounted(() => {
  load();
  timer = window.setInterval(load, 60000);
});

onUnmounted(() => {
  if (timer) clearInterval(timer);
});
</script>

<template>
  <div class="min-h-screen bg-[#0a0a0f] text-[#e2e2e2]">
    <header
      class="border-b border-[#1e1e2e] px-6 py-4 sticky top-0 bg-[#0a0a0f]/90 backdrop-blur-sm z-10"
    >
      <div class="max-w-6xl mx-auto flex items-center justify-between">
        <div class="flex items-center gap-3">
          <h1 class="text-xl font-bold tracking-tight">🎯 团队状态</h1>
          <span class="text-xs text-[#8888a0] bg-[#12121a] px-2 py-1 rounded"
            >{{ store.agents.length }} Agents</span
          >
        </div>
        <div class="flex items-center gap-4">
          <span v-if="lastUpdate" class="text-xs text-[#555]">Updated: {{ lastUpdate }}</span>
          <button
            @click="load"
            class="px-3 py-1.5 text-xs bg-[#12121a] border border-[#1e1e2e] rounded-lg hover:border-[#6366f1] transition-colors"
          >
            🔄 Refresh
          </button>
        </div>
      </div>
    </header>

    <main class="max-w-6xl mx-auto px-6 py-6">
      <div v-if="store.error" class="bg-red-500/10 border border-red-500/30 rounded-xl p-4 mb-6">
        <p class="text-red-400 text-sm">Error: {{ store.error }}</p>
      </div>

      <div v-if="store.blockers.length > 0" class="mb-6">
        <h2 class="text-sm font-semibold text-red-400 mb-2">⚠️ Blockers</h2>
        <div class="bg-red-500/10 border border-red-500/30 rounded-xl p-4">
          <ul class="space-y-1">
            <li v-for="(b, i) in store.blockers" :key="i" class="text-sm text-red-300">
              • {{ b }}
            </li>
          </ul>
        </div>
      </div>

      <SummaryBar class="mb-6" />

      <h2 class="text-sm font-semibold text-[#8888a0] mb-3">👥 Agents</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <AgentCard v-for="agent in store.agents" :key="agent.id" :agent="agent" />
      </div>

      <div v-if="store.agents.length === 0 && !store.error" class="text-center py-16 text-[#555]">
        Loading agent data...
      </div>
    </main>

    <footer class="border-t border-[#1e1e2e] px-6 py-4 mt-8">
      <div class="max-w-6xl mx-auto text-center text-xs text-[#444]">
        Data: /workspace/agents/patrol-latest.json · Refreshes every 60s
      </div>
    </footer>
  </div>
</template>
