import { useEffect, useState } from 'react'
import { AnimatePresence, motion } from 'framer-motion'
import { Menu, Sparkles, Volume2, VolumeX, X } from 'lucide-react'
import { NAV_ITEMS } from '../data/portfolio'
import { useActiveSection } from '../hooks/useActiveSection'
import { FiveLeafClover } from './icons/FiveLeafClover'
import { soundEngine } from '../utils/soundEngine'

interface GrimoireNavProps {
  soundEnabled: boolean
  onToggleSound: () => void
  reducedMotion: boolean
  onToggleReducedMotion: () => void
  onReplayIntro: () => void
}

const SECTION_IDS = NAV_ITEMS.map((item) => item.id)

export function GrimoireNav({
  soundEnabled,
  onToggleSound,
  reducedMotion,
  onToggleReducedMotion,
  onReplayIntro,
}: GrimoireNavProps) {
  const active = useActiveSection(SECTION_IDS)
  const [scrolled, setScrolled] = useState(false)
  const [menuOpen, setMenuOpen] = useState(false)

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 48)
    onScroll()
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  const scrollTo = (id: string) => {
    setMenuOpen(false)
    soundEngine.playPageTurn()
    const el = document.getElementById(id)
    if (el) el.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth' })
  }

  return (
    <header
      className={`fixed top-0 right-0 left-0 z-40 transition-all duration-500 ${
        scrolled ? 'px-3 pt-3 sm:px-6' : 'px-0 pt-0'
      }`}
    >
      <nav
        aria-label="Primary navigation"
        className={`mx-auto flex w-full items-center justify-between gap-2 transition-all duration-500 ${
          scrolled
            ? 'max-w-5xl rounded-sm border border-[#c4a55a]/30 bg-[#08100c]/88 px-3.5 py-2.5 shadow-[0_14px_40px_rgba(0,0,0,0.55)] backdrop-blur-md sm:px-4'
            : 'max-w-7xl border-b border-transparent bg-gradient-to-b from-[#060908]/90 via-[#060908]/45 to-transparent px-3.5 py-3.5 sm:px-8 sm:py-4'
        }`}
      >
        {/* Brand sigil */}
        <button
          type="button"
          onClick={() => scrollTo('home')}
          className="group flex min-w-0 shrink cursor-pointer items-center gap-2 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a]"
        >
          <FiveLeafClover
            className="h-6 w-6 shrink-0 transition-transform duration-500 group-hover:rotate-12 sm:h-7 sm:w-7"
            fillColor="#238b57"
            strokeColor="#c4a55a"
          />
          <span className="truncate font-display text-[11px] tracking-[0.16em] text-[#eae0c8] uppercase sm:text-[13px] sm:tracking-[0.24em]">
            The Grimoire
          </span>
        </button>

        {/* Desktop links */}
        <ul className="hidden items-center gap-1 md:flex">
          {NAV_ITEMS.map((item) => {
            const isActive = active === item.id
            return (
              <li key={item.id}>
                <button
                  type="button"
                  onClick={() => scrollTo(item.id)}
                  className={`relative cursor-pointer px-3.5 py-2 font-display text-[11px] tracking-[0.18em] uppercase transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a] ${
                    isActive ? 'text-[#eae0c8]' : 'text-[#8d9e92] hover:text-[#dfd0ae]'
                  }`}
                >
                  {item.label}
                  {isActive && (
                    <motion.span
                      layoutId="nav-active-underline"
                      transition={{ type: 'spring', stiffness: 360, damping: 32 }}
                      className="absolute right-3 bottom-0.5 left-3 h-px bg-gradient-to-r from-transparent via-[#c4a55a] to-transparent"
                    />
                  )}
                </button>
              </li>
            )
          })}
        </ul>

        {/* Right utility controls */}
        <div className="flex shrink-0 items-center gap-1.5 sm:gap-2">
          <button
            type="button"
            onClick={onToggleReducedMotion}
            aria-pressed={reducedMotion}
            title={reducedMotion ? 'Motion reduced (click to restore)' : 'Reduce motion'}
            className={`cursor-pointer rounded-sm border p-2 transition focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a] ${
              reducedMotion
                ? 'border-[#c4a55a]/70 bg-[#c4a55a]/15 text-[#dfc584]'
                : 'border-[#c4a55a]/25 bg-[#0e1f18]/50 text-[#8d9e92] hover:border-[#c4a55a]/55 hover:text-[#eae0c8]'
            }`}
          >
            <Sparkles className="h-3.5 w-3.5" />
            <span className="sr-only">Toggle reduced motion</span>
          </button>

          <button
            type="button"
            onClick={onToggleSound}
            aria-pressed={soundEnabled}
            title={soundEnabled ? 'Mute ambient sound' : 'Enable ambient sound'}
            className={`cursor-pointer rounded-sm border p-2 transition focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a] ${
              soundEnabled
                ? 'border-[#3ea873]/70 bg-[#238b57]/20 text-[#6dc497]'
                : 'border-[#c4a55a]/25 bg-[#0e1f18]/50 text-[#8d9e92] hover:border-[#c4a55a]/55 hover:text-[#eae0c8]'
            }`}
          >
            {soundEnabled ? <Volume2 className="h-3.5 w-3.5" /> : <VolumeX className="h-3.5 w-3.5" />}
            <span className="sr-only">Toggle ambient audio</span>
          </button>

          <button
            type="button"
            onClick={() => setMenuOpen((o) => !o)}
            aria-expanded={menuOpen}
            aria-label="Toggle mobile menu"
            className="cursor-pointer rounded-sm border border-[#c4a55a]/30 bg-[#0e1f18]/60 p-2 text-[#eae0c8] transition hover:border-[#c4a55a]/65 md:hidden"
          >
            {menuOpen ? <X className="h-4 w-4" /> : <Menu className="h-4 w-4" />}
          </button>
        </div>
      </nav>

      {/* Mobile navigation drawer */}
      <AnimatePresence>
        {menuOpen && (
          <motion.div
            initial={{ opacity: 0, y: -12 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -12 }}
            transition={{ duration: 0.28, ease: [0.22, 1, 0.36, 1] }}
            className="mx-3 mt-2 rounded-sm border border-[#c4a55a]/35 bg-[#08110c]/96 p-4 shadow-2xl backdrop-blur-lg md:hidden"
          >
            <ul className="flex flex-col gap-1">
              {NAV_ITEMS.map((item) => {
                const isActive = active === item.id
                return (
                  <li key={item.id}>
                    <button
                      type="button"
                      onClick={() => scrollTo(item.id)}
                      className={`flex w-full cursor-pointer items-center justify-between rounded-sm px-3 py-2.5 text-left font-display text-xs tracking-[0.2em] uppercase transition ${
                        isActive
                          ? 'bg-[#132b21] text-[#eae0c8]'
                          : 'text-[#8d9e92] hover:bg-[#102119] hover:text-[#dfd0ae]'
                      }`}
                    >
                      <span>{item.label}</span>
                      {isActive && <span className="h-1.5 w-1.5 rounded-full bg-[#4cc38a]" />}
                    </button>
                  </li>
                )
              })}
            </ul>
            <div className="mt-3 border-t border-[#c4a55a]/20 pt-3">
              <button
                type="button"
                onClick={() => {
                  setMenuOpen(false)
                  onReplayIntro()
                }}
                className="w-full cursor-pointer py-2 text-center font-display text-[10px] tracking-[0.22em] text-[#c4a55a] uppercase hover:text-[#eae0c8]"
              >
                Replay Opening Grimoire
              </button>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  )
}
