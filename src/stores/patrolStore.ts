import { defineStore } from "pinia";
import { ref, computed } from "vue";
import type { PatrolData } from "@/types/patrol";

export const usePatrolStore = defineStore("patrol", () => {
  const patrolData = ref<PatrolData | null>(null);
  const loading = ref(false);
  const error = ref<string | null>(null);

  const agents = computed(() => patrolData.value?.agents ?? []);
  const summary = computed(() => patrolData.value?.summary);
  const blockers = computed(() => patrolData.value?.blockers ?? []);

  function getStatusConfig(status: string) {
    const configs: Record<string, { label: string; color: string; bg: string; dot: string }> = {
      busy: {
        label: "Busy",
        color: "text-green-400",
        bg: "bg-green-500/20",
        dot: "bg-green-400 animate-pulse",
      },
      idle: {
        label: "Idle",
        color: "text-yellow-400",
        bg: "bg-yellow-500/20",
        dot: "bg-yellow-400",
      },
      offline: { label: "Offline", color: "text-red-400", bg: "bg-red-500/20", dot: "bg-red-400" },
      error: { label: "Error", color: "text-red-500", bg: "bg-red-600/20", dot: "bg-red-500" },
    };
    return configs[status] ?? configs.offline;
  }

  function getRoleLabel(role: string): string {
    const labels: Record<string, string> = {
      backend: "后端",
      frontend: "前端",
      analyst: "分析师",
      operation: "运维",
    };
    return labels[role] ?? role;
  }

  function getRoleColor(role: string): string {
    const colors: Record<string, string> = {
      backend: "bg-blue-500/20 text-blue-300",
      frontend: "bg-green-500/20 text-green-300",
      analyst: "bg-purple-500/20 text-purple-300",
      operation: "bg-orange-500/20 text-orange-300",
    };
    return colors[role] ?? "bg-gray-500/20 text-gray-300";
  }

  function parseSshHost(sshHost: string): { user: string; host: string } {
    if (!sshHost) return { user: "", host: "" };
    const atIdx = sshHost.indexOf("@");
    if (atIdx === -1) return { user: sshHost, host: "" };
    const user = sshHost.substring(0, atIdx);
    let host = sshHost.substring(atIdx + 1);
    if (host.includes("@")) {
      host = host.substring(host.lastIndexOf("@") + 1);
    }
    return { user, host };
  }

  function formatCommits(n: number): string {
    return n === 0 ? "-" : String(n);
  }

  return {
    patrolData,
    loading,
    error,
    agents,
    summary,
    blockers,
    getStatusConfig,
    getRoleLabel,
    getRoleColor,
    parseSshHost,
    formatCommits,
  };
});
