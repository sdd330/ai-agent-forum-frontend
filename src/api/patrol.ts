import type { PatrolData } from "@/types/patrol";

const DATA_URL = "/agents/patrol-latest.json";

export async function fetchPatrolData(): Promise<PatrolData> {
  const res = await fetch(DATA_URL + "?t=" + Date.now());
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}
