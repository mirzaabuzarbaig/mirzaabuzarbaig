import { useMemo } from 'react'
import { motion } from 'framer-motion'
import { ArrowUpRight, GitFork, Github, Star } from 'lucide-react'
import { PROFILE, SECONDARY_REPOS } from '../data/portfolio'
import { useGitHubData } from '../hooks/useGitHubData'

const LANG_COLORS = ['#2e9e66', '#c4a55a', '#5ba882', '#8f7742', '#d3c5a3', '#607d6b']

function cellBg(count: number): string {
  if (count <= 0) return 'bg-[#0e1c15]'
  if (count === 1) return 'bg-[#1a4732]'
  if (count <= 3) return 'bg-[#236946]'
  if (count <= 6) return 'bg-[#238b57]'
  return 'bg-[#4cc38a]'
}

export function GitHubSection() {
  const { data, isLive } = useGitHubData(PROFILE.githubUsername)

  const totalLangBytes = useMemo(
    () => Object.values(data.languages).reduce((sum, val) => sum + val, 0) || 1,
    [data.languages],
  )

  // Build 52-week full-year contribution grid (horizontally scrollable on mobile)
  const gridWeeks = useMemo(() => {
    const dates = Object.keys(data.dailyCounts).sort()
    const endDate = dates.length ? new Date(dates[dates.length - 1] + 'T00:00:00Z') : new Date()
    const totalWeeks = 52
    const start = new Date(endDate)
    start.setUTCDate(start.getUTCDate() - (totalWeeks * 7 - 1))

    const cols: Array<Array<{ date: string; count: number }>> = []
    for (let w = 0; w < totalWeeks; w++) {
      const days: Array<{ date: string; count: number }> = []
      for (let d = 0; d < 7; d++) {
        const cur = new Date(start)
        cur.setUTCDate(start.getUTCDate() + w * 7 + d)
        const iso = cur.toISOString().slice(0, 10)
        days.push({ date: iso, count: data.dailyCounts[iso] ?? 0 })
      }
      cols.push(days)
    }
    return cols
  }, [data.dailyCounts])

  const windowTotal = useMemo(
    () =>
      gridWeeks.reduce(
        (sum, wk) => sum + wk.reduce((ws, day) => ws + day.count, 0),
        0,
      ),
    [gridWeeks],
  )

  const stats = [
    { label: 'Public Repos', value: String(data.publicRepos) },
    { label: 'Recorded Commits', value: String(data.totalCommitsSampled) },
    { label: 'Stars', value: String(data.stars), icon: Star },
    { label: 'Forks', value: String(data.forks), icon: GitFork },
    { label: 'Followers / Following', value: `${data.followers} / ${data.following}` },
    { label: 'Active Since', value: data.createdLabel },
  ]

  return (
    <section className="relative px-5 py-20 sm:px-8 lg:py-28">
      <div className="mx-auto max-w-6xl">
        {/* Heading */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.35 }}
          transition={{ duration: 0.75, ease: [0.22, 1, 0.36, 1] }}
          className="mb-12 flex flex-col items-center justify-between gap-4 text-center sm:flex-row sm:text-left"
        >
          <div>
            <p className="font-display text-[11px] tracking-[0.3em] text-[#6dc497] uppercase">
              Archive Telemetry
            </p>
            <h2 className="mt-2 font-display text-3xl font-semibold tracking-[0.08em] text-[#eae0c8] sm:text-4xl">
              GitHub Chronicle
            </h2>
          </div>
          <a
            href={PROFILE.githubUrl}
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center gap-2 rounded-sm border border-[#c4a55a]/45 bg-[#0e1f18] px-4 py-2.5 font-display text-[11px] tracking-[0.18em] text-[#eae0c8] uppercase transition hover:border-[#c4a55a] hover:bg-[#153125]"
          >
            <Github className="h-4 w-4 text-[#c4a55a]" />
            <span>@{PROFILE.githubUsername}</span>
            <ArrowUpRight className="h-3.5 w-3.5 text-[#6dc497]" />
          </a>
        </motion.div>

        {/* Stats + Language Archive Ledger */}
        <motion.div
          initial={{ opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.8, ease: [0.22, 1, 0.36, 1] }}
          className="leather-folio rounded-md border border-[#c4a55a]/30 p-6 sm:p-8"
        >
          <div className="grid grid-cols-1 gap-8 lg:grid-cols-12">
            {/* Left: Repository stats */}
            <div className="lg:col-span-6">
              <div className="flex items-center justify-between border-b border-[#c4a55a]/20 pb-3">
                <h3 className="font-display text-xs tracking-[0.22em] text-[#c4a55a] uppercase">
                  I. Guild Record
                </h3>
                <span className="font-mono text-[10px] text-[#8d9e92]">
                  {isLive ? 'Live API' : 'Cached Snapshot'}
                </span>
              </div>
              <div className="mt-5 grid grid-cols-2 gap-3 sm:grid-cols-3">
                {stats.map((item) => (
                  <div
                    key={item.label}
                    className="rounded-sm border border-[#c4a55a]/16 bg-[#08120d]/80 p-3.5"
                  >
                    <p className="font-mono text-[10px] tracking-[0.06em] text-[#8d9e92] uppercase">
                      {item.label}
                    </p>
                    <p className="mt-1.5 font-display text-xl font-semibold text-[#eae0c8]">
                      {item.value}
                    </p>
                  </div>
                ))}
              </div>
            </div>

            {/* Right: Language distribution */}
            <div className="lg:col-span-6">
              <div className="flex items-center justify-between border-b border-[#c4a55a]/20 pb-3">
                <h3 className="font-display text-xs tracking-[0.22em] text-[#c4a55a] uppercase">
                  II. Languages in the Archive
                </h3>
                <span className="font-mono text-[10px] text-[#8d9e92]">Byte-weighted</span>
              </div>
              <div className="mt-5 space-y-3">
                {Object.entries(data.languages)
                  .slice(0, 6)
                  .map(([lang, bytes], idx) => {
                    const pct = (bytes / totalLangBytes) * 100
                    return (
                      <div key={lang} className="space-y-1">
                        <div className="flex items-center justify-between text-xs">
                          <span className="text-[#e0d6be]">{lang}</span>
                          <span className="font-mono text-[#a7b6aa]">{pct.toFixed(1)}%</span>
                        </div>
                        <div className="h-1.5 w-full overflow-hidden rounded-full bg-[#0a1510]">
                          <motion.div
                            initial={{ width: 0 }}
                            whileInView={{ width: `${pct}%` }}
                            viewport={{ once: true, amount: 0.4 }}
                            transition={{ duration: 0.85, delay: idx * 0.08, ease: 'easeOut' }}
                            className="h-full rounded-full"
                            style={{ backgroundColor: LANG_COLORS[idx % LANG_COLORS.length] }}
                          />
                        </div>
                      </div>
                    )
                  })}
              </div>
            </div>
          </div>

          {/* Contribution Activity Grid */}
          <div className="mt-9 border-t border-[#c4a55a]/20 pt-6">
            <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
              <h3 className="font-display text-xs tracking-[0.22em] text-[#c4a55a] uppercase">
                III. Contribution Activity
              </h3>
              <span className="font-mono text-[11px] text-[#9eb0a2]">
                {windowTotal} recorded commits (recent window) · Synced {data.updated}
              </span>
            </div>

            <div className="overflow-x-auto pb-2">
              <div className="flex w-max min-w-full justify-between gap-1">
                {gridWeeks.map((week, wIdx) => (
                  <div key={wIdx} className="flex flex-col gap-1">
                    {week.map((day) => (
                      <div
                        key={day.date}
                        title={`${day.date}: ${day.count} commit${day.count === 1 ? '' : 's'}`}
                        className={`h-3 w-3 rounded-[2px] border border-[#182d23]/70 sm:h-3.5 sm:w-3.5 ${cellBg(
                          day.count,
                        )}`}
                      />
                    ))}
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Secondary Repository Showcase */}
          <div className="mt-8 border-t border-[#c4a55a]/20 pt-6">
            <h3 className="mb-4 font-display text-xs tracking-[0.22em] text-[#c4a55a] uppercase">
              IV. Additional Repositories
            </h3>
            <div className="grid grid-cols-1 gap-3 sm:grid-cols-3">
              {SECONDARY_REPOS.map((repo) => (
                <a
                  key={repo.name}
                  href={repo.url}
                  target="_blank"
                  rel="noreferrer"
                  className="group flex flex-col justify-between rounded-sm border border-[#c4a55a]/20 bg-[#08120d]/75 p-4 transition hover:border-[#3ea873]/60 hover:bg-[#0f2219]"
                >
                  <div>
                    <div className="flex items-center justify-between">
                      <span className="font-display text-sm tracking-[0.06em] text-[#eae0c8]">
                        {repo.name}
                      </span>
                      <ArrowUpRight className="h-3.5 w-3.5 text-[#8d9e92] transition group-hover:text-[#6dc497]" />
                    </div>
                    <p className="mt-1.5 text-xs leading-relaxed text-[#9cb0a0]">
                      {repo.description}
                    </p>
                  </div>
                  <span className="mt-3 font-mono text-[10px] text-[#c4a55a]/85">
                    {repo.language}
                  </span>
                </a>
              ))}
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  )
}
