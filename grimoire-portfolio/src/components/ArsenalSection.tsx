import { useState } from 'react'
import { AnimatePresence, motion } from 'framer-motion'
import {
  Code2,
  Database,
  Layout,
  Server,
  Sparkles,
  Wrench,
} from 'lucide-react'
import { ARSENAL_CATEGORIES, type ArsenalSkill } from '../data/portfolio'
import { soundEngine } from '../utils/soundEngine'

const CATEGORY_ICONS = {
  languages: Code2,
  frontend: Layout,
  backend: Server,
  databases: Database,
  tools: Wrench,
} as const

export function ArsenalSection() {
  const [activeId, setActiveId] = useState(ARSENAL_CATEGORIES[0].id)
  const [selectedSkill, setSelectedSkill] = useState<ArsenalSkill | null>(
    ARSENAL_CATEGORIES[0].skills[0],
  )

  const activeCategory =
    ARSENAL_CATEGORIES.find((cat) => cat.id === activeId) ?? ARSENAL_CATEGORIES[0]

  const switchCategory = (id: string) => {
    if (id === activeId) return
    soundEngine.playPageTurn()
    setActiveId(id)
    const next = ARSENAL_CATEGORIES.find((cat) => cat.id === id)
    setSelectedSkill(next?.skills[0] ?? null)
  }

  return (
    <section id="arsenal" className="relative scroll-mt-24 px-5 py-24 sm:px-8 lg:py-32">
      <div className="mx-auto max-w-6xl">
        {/* Heading */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.35 }}
          transition={{ duration: 0.75, ease: [0.22, 1, 0.36, 1] }}
          className="mb-12 text-center"
        >
          <p className="font-display text-[11px] tracking-[0.3em] text-[#6dc497] uppercase">
            Chapter II
          </p>
          <h2 className="mt-2 font-display text-3xl font-semibold tracking-[0.08em] text-[#eae0c8] sm:text-4xl">
            The Arsenal
          </h2>
          <p className="mx-auto mt-3 max-w-xl text-sm text-[#8d9e92] sm:text-base">
            Select a tome to turn the page and inspect the languages, frameworks, databases, and
            instruments used across my projects.
          </p>
        </motion.div>

        {/* Interactive Tome Tabs */}
        <div
          role="tablist"
          aria-label="Technical skill categories"
          className="mb-8 flex flex-wrap justify-center gap-2 sm:gap-3"
        >
          {ARSENAL_CATEGORIES.map((cat) => {
            const Icon = CATEGORY_ICONS[cat.id as keyof typeof CATEGORY_ICONS] ?? Sparkles
            const isActive = cat.id === activeId
            return (
              <button
                key={cat.id}
                role="tab"
                type="button"
                aria-selected={isActive}
                onClick={() => switchCategory(cat.id)}
                className={`relative flex cursor-pointer items-center gap-2 rounded-sm border px-4 py-2.5 font-display text-[11px] tracking-[0.16em] uppercase transition-all focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a] ${
                  isActive
                    ? 'border-[#c4a55a] bg-[#132b21] text-[#eae0c8] shadow-[0_0_24px_rgba(35,139,87,0.22)]'
                    : 'border-[#c4a55a]/22 bg-[#0a130f]/70 text-[#8d9e92] hover:border-[#c4a55a]/55 hover:text-[#dfd0ae]'
                }`}
              >
                <Icon className={`h-3.5 w-3.5 ${isActive ? 'text-[#4cc38a]' : 'text-[#c4a55a]/70'}`} />
                <span>{cat.title}</span>
                {isActive && (
                  <motion.span
                    layoutId="arsenal-tab-glow"
                    transition={{ type: 'spring', stiffness: 380, damping: 32 }}
                    className="absolute right-2 -bottom-px left-2 h-[2px] bg-[#c4a55a]"
                  />
                )}
              </button>
            )
          })}
        </div>

        {/* Animated Grimoire Spell Page */}
        <div className="leather-folio relative overflow-hidden rounded-md border border-[#c4a55a]/32 p-6 sm:p-10">
          <div className="pointer-events-none absolute inset-3 rounded-sm border border-[#c4a55a]/16" />

          <AnimatePresence mode="wait">
            <motion.div
              key={activeCategory.id}
              initial={{ opacity: 0, rotateY: -6, x: 18 }}
              animate={{ opacity: 1, rotateY: 0, x: 0 }}
              exit={{ opacity: 0, rotateY: 6, x: -18 }}
              transition={{ duration: 0.36, ease: [0.22, 1, 0.36, 1] }}
              className="relative"
            >
              <div className="flex flex-col justify-between gap-4 border-b border-[#c4a55a]/20 pb-6 sm:flex-row sm:items-end">
                <div>
                  <span className="font-display text-[10px] tracking-[0.28em] text-[#c4a55a] uppercase">
                    Tome {activeCategory.numeral}
                  </span>
                  <h3 className="mt-1 font-display text-2xl font-semibold tracking-[0.06em] text-[#eae0c8]">
                    {activeCategory.title}
                  </h3>
                  <p className="mt-1.5 max-w-2xl font-serif text-lg text-[#a8b6ab] italic">
                    {activeCategory.subtitle}
                  </p>
                </div>
                <span className="font-mono text-[11px] tracking-[0.14em] text-[#8d9e92]">
                  {activeCategory.skills.length} inscribed entries
                </span>
              </div>

              {/* Skill Cards Grid (zero fake percentages) */}
              <div className="mt-7 grid grid-cols-1 gap-3.5 sm:grid-cols-2 lg:grid-cols-3">
                {activeCategory.skills.map((skill, idx) => {
                  const isSelected = selectedSkill?.name === skill.name
                  return (
                    <motion.button
                      key={skill.name}
                      type="button"
                      onClick={() => {
                        soundEngine.playChime()
                        setSelectedSkill(skill)
                      }}
                      onMouseEnter={() => setSelectedSkill(skill)}
                      initial={{ opacity: 0, y: 12 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: idx * 0.04, duration: 0.32 }}
                      className={`group relative flex cursor-pointer flex-col items-start rounded-sm border p-4 text-left transition-all duration-300 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a] ${
                        isSelected
                          ? 'border-[#c4a55a]/75 bg-[#153125]/90 shadow-[0_10px_28px_rgba(0,0,0,0.4)]'
                          : 'border-[#c4a55a]/20 bg-[#0a1510]/70 hover:-translate-y-0.5 hover:border-[#3ea873]/60 hover:bg-[#10241b]'
                      }`}
                    >
                      <div className="flex w-full items-center justify-between">
                        <span className="font-display text-base font-medium tracking-[0.06em] text-[#eae0c8]">
                          {skill.name}
                        </span>
                        <span
                          className={`h-2 w-2 rotate-45 transition-colors ${
                            isSelected
                              ? 'bg-[#4cc38a]'
                              : 'bg-[#c4a55a]/45 group-hover:bg-[#c4a55a]'
                          }`}
                        />
                      </div>
                      <p className="mt-2 text-xs leading-relaxed text-[#9fb0a3]">{skill.note}</p>
                    </motion.button>
                  )
                })}
              </div>

              {/* Active entry inscription bar */}
              {selectedSkill && (
                <div className="mt-7 flex items-center gap-3 rounded-sm border border-[#c4a55a]/20 bg-[#070f0b]/85 px-4 py-3 text-xs text-[#c7d1c9]">
                  <Sparkles className="h-4 w-4 shrink-0 text-[#4cc38a]" />
                  <span>
                    <strong className="font-display tracking-[0.12em] text-[#dfc584] uppercase">
                      {selectedSkill.name}:
                    </strong>{' '}
                    {selectedSkill.note}
                  </span>
                </div>
              )}
            </motion.div>
          </AnimatePresence>
        </div>
      </div>
    </section>
  )
}
