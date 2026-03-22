export interface PatrolAgent {
  id: string;
  name: string;
  role: string;
  emoji: string;
  status: "busy" | "idle" | "offline" | "error";
  runtime: "native" | "docker";
  containerName?: string;
  lastCommit: string | null;
  lastCommitTime: string | null;
  lastCommitMsg: string | null;
  lastCommitAgo: string | null;
  version: string;
  model: string;
  contextUsage: number | null;
  contextTokens: string | null;
  port8080: boolean | null;
  uncommittedFiles: number | null;
  todayNotes?: boolean;
  todayNotesSize?: number;
  task: string;
  sshHost: string;
  todayCommits: number;
}

export interface PatrolSummary {
  totalAgents: number;
  onlineCount: number;
  offlineCount: number;
  blockerCount: number;
  totalCommitsToday: number;
}

export interface PatrolData {
  timestamp: string;
  patrolId: string;
  agents: PatrolAgent[];
  blockers: string[];
  summary: PatrolSummary;
}
