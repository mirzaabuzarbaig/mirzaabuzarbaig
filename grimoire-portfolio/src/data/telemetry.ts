export interface TelemetrySnapshot {
  updated: string
  source: string
  publicRepos: number
  stars: number
  forks: number
  followers: number
  following: number
  createdLabel: string
  totalCommitsSampled: number
  languages: Record<string, number>
  dailyCounts: Record<string, number>
  repoCommits: Array<{ name: string; count: number }>
}

/**
 * Verified fallback snapshot captured from the public GitHub REST API
 * so the GitHub section stays accurate if unauthenticated rate limits occur.
 */
export const FALLBACK_TELEMETRY: TelemetrySnapshot = {
  updated: '2027-01-01',
  source: 'Cached GitHub REST snapshot',
  publicRepos: 7,
  stars: 0,
  forks: 0,
  followers: 0,
  following: 1,
  createdLabel: 'Oct 2025',
  totalCommitsSampled: 88,
  languages: {
    Java: 345178,
    JavaScript: 339338,
    TypeScript: 296007,
    HTML: 151636,
    Python: 126945,
    CSS: 117392,
  },
  repoCommits: [
    { name: 'KindHarvest', count: 39 },
    { name: 'FoodForAll', count: 26 },
    { name: 'mirzaabuzarbaig', count: 7 },
    { name: 'agentic-rag-schedule-assistant', count: 5 },
    { name: 'rag', count: 5 },
  ],
  dailyCounts: {
    '2026-02-22': 3,
    '2026-03-16': 7,
    '2026-04-08': 3,
    '2026-04-09': 5,
    '2026-04-10': 1,
    '2026-04-12': 1,
    '2026-04-13': 1,
    '2026-04-16': 1,
    '2026-04-17': 2,
    '2026-04-18': 12,
    '2026-08-07': 3,
    '2026-08-09': 5,
    '2026-09-07': 2,
    '2026-09-08': 3,
    '2026-10-14': 3,
    '2027-01-01': 7,
  },
}
