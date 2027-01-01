import { useEffect, useState } from 'react'
import { FALLBACK_TELEMETRY, type TelemetrySnapshot } from '../data/telemetry'

interface GitHubState {
  data: TelemetrySnapshot
  loading: boolean
  isLive: boolean
}

/**
 * Fetches live public GitHub telemetry for the given user.
 * Gracefully falls back to the verified snapshot if rate-limited or offline.
 */
export function useGitHubData(username: string): GitHubState {
  const [state, setState] = useState<GitHubState>({
    data: FALLBACK_TELEMETRY,
    loading: true,
    isLive: false,
  })

  useEffect(() => {
    let cancelled = false

    async function load() {
      try {
        const headers = { Accept: 'application/vnd.github+json' }
        const [userRes, reposRes] = await Promise.all([
          fetch(`https://api.github.com/users/${username}`, { headers }),
          fetch(`https://api.github.com/users/${username}/repos?per_page=100`, { headers }),
        ])
        if (!userRes.ok || !reposRes.ok) throw new Error('GitHub API unavailable')

        const user = await userRes.json()
        const repos: Array<{
          name: string
          stargazers_count?: number
          forks_count?: number
        }> = await reposRes.json()

        const stars = repos.reduce((sum, r) => sum + (r.stargazers_count ?? 0), 0)
        const forks = repos.reduce((sum, r) => sum + (r.forks_count ?? 0), 0)
        const createdLabel = user.created_at
          ? new Date(user.created_at).toLocaleDateString('en-US', {
              month: 'short',
              year: 'numeric',
            })
          : FALLBACK_TELEMETRY.createdLabel

        // Keep snapshot languages/commits unless we cleanly receive full live language data
        const langTotals: Record<string, number> = {}
        const langResponses = await Promise.allSettled(
          repos.map((r) =>
            fetch(`https://api.github.com/repos/${username}/${r.name}/languages`, { headers }).then(
              (res) => (res.ok ? res.json() : null),
            ),
          ),
        )
        for (const res of langResponses) {
          if (res.status === 'fulfilled' && res.value && typeof res.value === 'object') {
            for (const [k, v] of Object.entries(res.value as Record<string, number>)) {
              langTotals[k] = (langTotals[k] ?? 0) + Number(v)
            }
          }
        }

        const sortedLangs = Object.fromEntries(
          Object.entries(langTotals)
            .sort(([, a], [, b]) => b - a)
            .slice(0, 6),
        )

        if (!cancelled) {
          setState({
            loading: false,
            isLive: true,
            data: {
              ...FALLBACK_TELEMETRY,
              updated: new Date().toISOString().slice(0, 10),
              source: 'Live GitHub REST API',
              publicRepos: user.public_repos ?? repos.length,
              stars,
              forks,
              followers: user.followers ?? 0,
              following: user.following ?? 0,
              createdLabel,
              languages: Object.keys(sortedLangs).length ? sortedLangs : FALLBACK_TELEMETRY.languages,
            },
          })
        }
      } catch {
        if (!cancelled) {
          setState({
            data: FALLBACK_TELEMETRY,
            loading: false,
            isLive: false,
          })
        }
      }
    }

    void load()
    return () => {
      cancelled = true
    }
  }, [username])

  return state
}
