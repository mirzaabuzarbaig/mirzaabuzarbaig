import { useEffect, useState } from 'react'
import { createPortal } from 'react-dom'
import { AnimatePresence, motion } from 'framer-motion'
import { ArrowUpRight, BookOpen, ExternalLink, Github, X } from 'lucide-react'
import { QUEST_PROJECTS, type QuestProject } from '../data/portfolio'
import { FiveLeafClover } from './icons/FiveLeafClover'
import { soundEngine } from '../utils/soundEngine'

function QuestOverlayAccent({ kind }: { kind: QuestProject['themeKind'] }) {
  if (kind === 'map') {
    return (
      <svg
        viewBox="0 0 320 180"
        className="pointer-events-none absolute inset-0 h-full w-full opacity-0 transition-opacity duration-500 group-hover:opacity-100"
        aria-hidden="true"
      >
        <path
          d="M 48 128 Q 130 58 190 98 T 274 52"
          fill="none"
          stroke="#4cc38a"
          strokeWidth="1.6"
          strokeDasharray="5 5"
        />
        <circle cx="48" cy="128" r="4" fill="#c4a55a" />
        <circle cx="190" cy="98" r="3.5" fill="#4cc38a" />
        <circle cx="274" cy="52" r="4" fill="#eae0c8" />
      </svg>
    )
  }
  if (kind === 'runes') {
    return (
      <svg
        viewBox="0 0 320 180"
        className="pointer-events-none absolute inset-0 h-full w-full opacity-0 transition-opacity duration-500 group-hover:opacity-100"
        aria-hidden="true"
      >
        <line x1="78" y1="62" x2="160" y2="90" stroke="#c4a55a" strokeOpacity="0.6" strokeWidth="1" />
        <line x1="160" y1="90" x2="246" y2="66" stroke="#4cc38a" strokeOpacity="0.65" strokeWidth="1" />
        <circle cx="78" cy="62" r="5" fill="none" stroke="#c4a55a" strokeWidth="1.2" />
        <circle cx="160" cy="90" r="6" fill="none" stroke="#4cc38a" strokeWidth="1.2" />
        <circle cx="246" cy="66" r="5" fill="none" stroke="#c4a55a" strokeWidth="1.2" />
      </svg>
    )
  }
  return (
    <svg
      viewBox="0 0 320 180"
      className="pointer-events-none absolute inset-0 h-full w-full opacity-0 transition-opacity duration-500 group-hover:opacity-100"
      aria-hidden="true"
    >
      <rect x="20" y="20" width="280" height="140" fill="none" stroke="#c4a55a" strokeOpacity="0.45" strokeWidth="1" strokeDasharray="4 4" />
      <line x1="36" y1="142" x2="146" y2="142" stroke="#4cc38a" strokeWidth="1.5" strokeOpacity="0.7" />
    </svg>
  )
}

export function QuestsSection() {
  const [selected, setSelected] = useState<QuestProject | null>(null)

  useEffect(() => {
    if (!selected) return
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setSelected(null)
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [selected])

  const openQuest = (quest: QuestProject) => {
    soundEngine.playPageTurn()
    setSelected(quest)
  }

  return (
    <section id="quests" className="relative scroll-mt-24 px-5 py-24 sm:px-8 lg:py-32">
      <div className="mx-auto max-w-6xl">
        {/* Heading */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.35 }}
          transition={{ duration: 0.75, ease: [0.22, 1, 0.36, 1] }}
          className="mb-14 text-center"
        >
          <p className="font-display text-[11px] tracking-[0.3em] text-[#6dc497] uppercase">
            Chapter III
          </p>
          <h2 className="mt-2 font-display text-3xl font-semibold tracking-[0.08em] text-[#eae0c8] sm:text-4xl">
            Quests &amp; Chronicles
          </h2>
          <p className="mx-auto mt-3 max-w-xl text-sm text-[#8d9e92] sm:text-base">
            Real software systems built from concept to repository. Inspect any card to open its
            full quest dossier.
          </p>
        </motion.div>

        {/* Quest Cards Grid */}
        <div className="grid grid-cols-1 gap-7 lg:grid-cols-3">
          {QUEST_PROJECTS.map((quest, idx) => (
            <motion.article
              key={quest.id}
              initial={{ opacity: 0, y: 28 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, amount: 0.2 }}
              transition={{ duration: 0.7, delay: idx * 0.1, ease: [0.22, 1, 0.36, 1] }}
              className="group leather-folio flex h-full flex-col overflow-hidden rounded-md border border-[#c4a55a]/30 transition-all duration-500 hover:-translate-y-1.5 hover:border-[#c4a55a]/70"
            >
              {/* Artwork */}
              <button
                type="button"
                onClick={() => openQuest(quest)}
                className="relative block aspect-video w-full cursor-pointer overflow-hidden border-b border-[#c4a55a]/25 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a]"
                aria-label={`Inspect details for ${quest.title}`}
              >
                <img
                  src={quest.image}
                  alt={quest.imageAlt}
                  className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-105"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-[#08100c] via-transparent to-[#08100c]/20 opacity-85" />
                <QuestOverlayAccent kind={quest.themeKind} />
                <span className="absolute top-3 left-3 rounded-sm border border-[#c4a55a]/55 bg-[#08100c]/85 px-2.5 py-1 font-display text-[10px] tracking-[0.22em] text-[#dfc584] backdrop-blur-sm">
                  {quest.numeral}
                </span>
              </button>

              {/* Card Body */}
              <div className="flex flex-1 flex-col p-6">
                <h3 className="font-display text-xl font-semibold tracking-[0.04em] text-[#eae0c8]">
                  {quest.title}
                </h3>
                <p className="mt-1 font-serif text-base text-[#6dc497] italic">{quest.tagline}</p>
                <p className="mt-3 text-sm leading-relaxed text-[#a8b5ab]">{quest.description}</p>

                {/* Tech pills */}
                <div className="mt-5 flex flex-wrap gap-1.5">
                  {quest.technologies.map((tech) => (
                    <span
                      key={tech}
                      className="rounded-sm border border-[#c4a55a]/22 bg-[#0a1611] px-2 py-0.5 font-mono text-[11px] text-[#d5cab0]"
                    >
                      {tech}
                    </span>
                  ))}
                </div>

                {/* Actions */}
                <div className="mt-auto flex flex-wrap items-center gap-2.5 border-t border-[#c4a55a]/18 pt-5 text-xs">
                  <button
                    type="button"
                    onClick={() => openQuest(quest)}
                    className="inline-flex cursor-pointer items-center gap-1.5 rounded-sm border border-[#c4a55a]/45 bg-[#122a1f] px-3 py-2 font-display text-[10px] tracking-[0.16em] text-[#eae0c8] uppercase transition hover:border-[#dfc584] hover:bg-[#193b2b]"
                  >
                    <BookOpen className="h-3.5 w-3.5 text-[#c4a55a]" />
                    <span>Details</span>
                  </button>

                  <a
                    href={quest.githubUrl}
                    target="_blank"
                    rel="noreferrer"
                    className="inline-flex items-center gap-1.5 rounded-sm border border-[#c4a55a]/25 px-3 py-2 font-display text-[10px] tracking-[0.16em] text-[#dfd0ae] uppercase transition hover:border-[#4cc38a]/70 hover:text-[#f5ebd4]"
                  >
                    <Github className="h-3.5 w-3.5" />
                    <span>View Source</span>
                  </a>

                  {quest.liveUrl && (
                    <a
                      href={quest.liveUrl}
                      target="_blank"
                      rel="noreferrer"
                      className="inline-flex items-center gap-1 px-1.5 py-2 font-display text-[10px] tracking-[0.16em] text-[#6dc497] uppercase transition hover:text-[#eae0c8]"
                    >
                      <span>Live Demo</span>
                      <ArrowUpRight className="h-3.5 w-3.5" />
                    </a>
                  )}
                </div>
              </div>
            </motion.article>
          ))}
        </div>
      </div>

      {/* Expandable Cinematic Quest Dossier Modal rendered in a portal above the header */}
      {typeof document !== 'undefined' &&
        createPortal(
          <AnimatePresence>
            {selected && (
              <motion.div
                key="quest-modal"
                role="dialog"
                aria-modal="true"
                aria-labelledby="quest-modal-title"
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                onClick={() => setSelected(null)}
                className="fixed inset-0 z-[70] flex items-center justify-center bg-[#040705]/88 p-4 backdrop-blur-md sm:p-6"
              >
                <motion.div
                  initial={{ opacity: 0, scale: 0.94, y: 18 }}
                  animate={{ opacity: 1, scale: 1, y: 0 }}
                  exit={{ opacity: 0, scale: 0.95, y: 14 }}
                  transition={{ duration: 0.32, ease: [0.22, 1, 0.36, 1] }}
                  onClick={(e) => e.stopPropagation()}
                  className="leather-folio relative max-h-[92vh] w-full max-w-2xl overflow-y-auto rounded-md border border-[#c4a55a]/50"
                >
                  <button
                    type="button"
                    onClick={() => setSelected(null)}
                    aria-label="Close quest details"
                    className="absolute top-3.5 right-3.5 z-10 cursor-pointer rounded-sm border border-[#c4a55a]/45 bg-[#08100c]/88 p-2 text-[#eae0c8] transition hover:border-[#c4a55a]"
                  >
                    <X className="h-4 w-4" />
                  </button>

                  <div className="relative h-48 w-full overflow-hidden border-b border-[#c4a55a]/30 sm:h-60">
                    <img
                      src={selected.image}
                      alt={selected.imageAlt}
                      className="h-full w-full object-cover"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-[#0b1510] via-transparent to-transparent" />
                  </div>

                  <div className="p-5 sm:p-7">
                    <div className="flex items-center gap-2 text-[#c4a55a]">
                      <FiveLeafClover className="h-5 w-5" fillColor="#238b57" strokeColor="#c4a55a" />
                      <span className="font-display text-[10px] tracking-[0.26em] uppercase">
                        {selected.numeral} · Archive Dossier
                      </span>
                    </div>

                    <h3
                      id="quest-modal-title"
                      className="mt-2 font-display text-2xl font-semibold tracking-[0.05em] text-[#eae0c8] sm:text-3xl"
                    >
                      {selected.title}
                    </h3>
                    <p className="mt-1 font-serif text-lg text-[#6dc497] italic">{selected.tagline}</p>
                    <p className="mt-3 text-sm leading-relaxed text-[#c6d0c8]">
                      {selected.description}
                    </p>

                    <ul className="mt-4 space-y-2 border-t border-[#c4a55a]/20 pt-4 text-sm text-[#b7c4ba]">
                      {selected.details.map((line) => (
                        <li key={line} className="flex items-start gap-2.5">
                          <span className="mt-2 h-1.5 w-1.5 shrink-0 rotate-45 bg-[#4cc38a]" />
                          <span>{line}</span>
                        </li>
                      ))}
                    </ul>

                    <div className="mt-5 flex flex-wrap gap-2">
                      {selected.technologies.map((tech) => (
                        <span
                          key={tech}
                          className="rounded-sm border border-[#c4a55a]/30 bg-[#0a1611] px-2.5 py-1 font-mono text-[11px] text-[#e0d2b4]"
                        >
                          {tech}
                        </span>
                      ))}
                    </div>

                    <div className="mt-6 flex flex-wrap items-center gap-3">
                      <a
                        href={selected.githubUrl}
                        target="_blank"
                        rel="noreferrer"
                        className="inline-flex items-center gap-2 rounded-sm border border-[#c4a55a]/75 bg-[#132c20] px-5 py-2.5 font-display text-xs tracking-[0.18em] text-[#eae0c8] uppercase transition hover:border-[#dfc584] hover:bg-[#193b2b]"
                      >
                        <Github className="h-4 w-4" />
                        <span>View Source</span>
                      </a>
                      {selected.liveUrl && (
                        <a
                          href={selected.liveUrl}
                          target="_blank"
                          rel="noreferrer"
                          className="inline-flex items-center gap-2 rounded-sm border border-[#3ea873]/60 bg-[#0a1b13] px-5 py-2.5 font-display text-xs tracking-[0.18em] text-[#6dc497] uppercase transition hover:border-[#6dc497] hover:text-[#eae0c8]"
                        >
                          <ExternalLink className="h-4 w-4" />
                          <span>Live Demo</span>
                        </a>
                      )}
                    </div>
                  </div>
                </motion.div>
              </motion.div>
            )}
          </AnimatePresence>,
          document.body,
        )}
    </section>
  )
}
