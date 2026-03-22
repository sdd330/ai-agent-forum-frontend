<script setup lang="ts">
import { computed } from "vue";
import { usePatrolStore } from "@/stores/patrolStore";
import type { PatrolAgent } from "@/types/patrol";

const props = defineProps<{
  agent: PatrolAgent;
}>();

const store = usePatrolStore();

const status = computed(() => store.getStatusConfig(props.agent.status));
const ssh = computed(() => store.parseSshHost(props.agent.sshHost));
const roleLabel = computed(() => store.getRoleLabel(props.agent.role));
const roleColor = computed(() => store.getRoleColor(props.agent.role));
const commits = computed(() => store.formatCommits(props.agent.todayCommits));
</script>

<template>
  <div
    class="agent-card rounded-xl border border-[#1e1e2e] bg-[#12121a] p-4 hover:border-[#6366f1] transition-all duration-200 cursor-default"
  >
    <div class="flex items-start gap-3 mb-4">
      <span class="text-4xl leading-none">{{ agent.emoji }}</span>
      <div class="flex-1 min-w-0">
        <div class="flex items-center gap-2 flex-wrap">
          <h3 class="text-base font-bold text-[#e2e2e2]">{{ agent.name }}</h3>
          <span
            class="inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full text-xs border"
            :class="[status.bg, status.color]"
          >
            <span class="w-1.5 h-1.5 rounded-full" :class="status.dot" />
            {{ status.label }}
          </span>
        </div>
        <div class="flex items-center gap-2 mt-1.5">
          <span class="inline-flex items-center px-1.5 py-0.5 rounded text-xs" :class="roleColor">{{
            roleLabel
          }}</span>
          <span class="text-xs text-[#8888a0]">
            {{
              agent.runtime === "docker" && agent.containerName
                ? `🐳 ${agent.containerName}`
                : "🖥️ Native"
            }}
          </span>
        </div>
      </div>
    </div>

    <div class="bg-[#0a0a0f] rounded-lg p-2.5 mb-3">
      <p class="text-[10px] text-[#555] uppercase tracking-wide mb-1">Current Task</p>
      <p class="text-sm text-[#e2e2e2] leading-snug">{{ agent.task || "No task" }}</p>
    </div>

    <div class="grid grid-cols-2 gap-2 mb-3">
      <div class="bg-[#0a0a0f] rounded-lg p-2">
        <p class="text-[10px] text-[#555] uppercase">Commits Today</p>
        <p class="text-xl font-bold text-[#e2e2e2] mt-0.5">{{ commits }}</p>
      </div>
      <div class="bg-[#0a0a0f] rounded-lg p-2">
        <p class="text-[10px] text-[#555] uppercase">Context</p>
        <p
          class="text-xl font-bold mt-0.5"
          :class="
            agent.contextUsage !== null && agent.contextUsage > 80
              ? 'text-red-400'
              : 'text-[#e2e2e2]'
          "
        >
          {{ agent.contextUsage !== null ? `${agent.contextUsage}%` : "-" }}
        </p>
        <p v-if="agent.contextTokens" class="text-[10px] text-[#555] mt-0.5">
          {{ agent.contextTokens }}
        </p>
      </div>
    </div>

    <div v-if="agent.lastCommitMsg" class="bg-[#0a0a0f] rounded-lg p-2 mb-3">
      <p class="text-[10px] text-[#555] uppercase mb-1">Last Commit</p>
      <div class="flex items-center gap-2">
        <a
          :href="`#${agent.lastCommit}`"
          class="text-xs font-mono text-[#6366f1] hover:underline"
          >{{ agent.lastCommit?.slice(0, 7) }}</a
        >
        <span class="text-xs text-[#8888a0] truncate flex-1">{{ agent.lastCommitMsg }}</span>
      </div>
      <p v-if="agent.lastCommitAgo" class="text-[10px] text-[#555] mt-0.5">
        {{ agent.lastCommitAgo }}
      </p>
    </div>

    <div
      class="flex items-center justify-between text-xs text-[#555] pt-2 border-t border-[#1e1e2e]"
    >
      <span class="font-mono">{{ agent.version }}</span>
      <span class="truncate max-w-[100px]" :title="agent.model">{{ agent.model }}</span>
    </div>
    <div v-if="ssh.host" class="mt-1 text-xs text-[#444] font-mono">
      🖥️ {{ ssh.user }}@{{ ssh.host }}
    </div>
  </div>
</template>

<style scoped>
.agent-card {
  min-width: 260px;
}
</style>
