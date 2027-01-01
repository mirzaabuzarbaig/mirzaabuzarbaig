import { useEffect, useState } from 'react'
import { AnimatePresence, MotionConfig } from 'framer-motion'
import { AboutSection } from './components/AboutSection'
import { ArsenalSection } from './components/ArsenalSection'
import { CinematicIntro } from './components/CinematicIntro'
import { ContactSection } from './components/ContactSection'
import { CursorAura } from './components/CursorAura'
import { GitHubSection } from './components/GitHubSection'
import { GrimoireNav } from './components/GrimoireNav'
import { HeroSection } from './components/HeroSection'
import { JourneySection } from './components/JourneySection'
import { ManaCanvas } from './components/ManaCanvas'
import { QuestsSection } from './components/QuestsSection'
import { SectionDivider } from './components/SectionDivider'
import { soundEngine } from './utils/soundEngine'

const INTRO_STORAGE_KEY = 'grimoire_intro_seen_v1'

export default function App() {
  const [showIntro, setShowIntro] = useState<boolean>(() => {
    try {
      return window.sessionStorage.getItem(INTRO_STORAGE_KEY) !== '1'
    } catch {
      return true
    }
  })

  const [reducedMotion, setReducedMotion] = useState<boolean>(() => {
    if (typeof window === 'undefined') return false
    return window.matchMedia('(prefers-reduced-motion: reduce)').matches
  })

  // Ambient sound strictly OFF by default per accessibility & UX guidelines
  const [soundEnabled, setSoundEnabled] = useState(false)

  useEffect(() => {
    document.documentElement.classList.toggle('reduced-motion-active', reducedMotion)
  }, [reducedMotion])

  useEffect(() => {
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)')
    const onChange = (e: MediaQueryListEvent) => setReducedMotion(e.matches)
    mq.addEventListener('change', onChange)
    return () => mq.removeEventListener('change', onChange)
  }, [])

  const finishIntro = () => {
    setShowIntro(false)
    try {
      window.sessionStorage.setItem(INTRO_STORAGE_KEY, '1')
    } catch {
      // sessionStorage unavailable
    }
  }

  const replayIntro = () => {
    window.scrollTo({ top: 0, behavior: 'auto' })
    setShowIntro(true)
  }

  const toggleSound = () => {
    const next = !soundEnabled
    setSoundEnabled(next)
    soundEngine.setEnabled(next)
  }

  return (
    <MotionConfig reducedMotion={reducedMotion ? 'always' : 'user'}>
      <div className="grimoire-grain relative min-h-screen bg-[#060908] text-[#eae0c8]">
        {/* Atmospheric mana particles & subtle desktop cursor light */}
        <ManaCanvas disabled={reducedMotion} />
        <CursorAura disabled={reducedMotion} />

        {/* Cinematic Opening Grimoire Sequence */}
        <AnimatePresence>
          {showIntro && (
            <CinematicIntro
              key="intro"
              onComplete={finishIntro}
              reducedMotion={reducedMotion}
            />
          )}
        </AnimatePresence>

        {/* Functional Sticky Grimoire Navigation */}
        <GrimoireNav
          soundEnabled={soundEnabled}
          onToggleSound={toggleSound}
          reducedMotion={reducedMotion}
          onToggleReducedMotion={() => setReducedMotion((v) => !v)}
          onReplayIntro={replayIntro}
        />

        <main className="relative z-20">
          <HeroSection reducedMotion={reducedMotion} ready={!showIntro} />
          <SectionDivider label="Folio" />
          <AboutSection />
          <SectionDivider label="Arsenal" />
          <ArsenalSection />
          <SectionDivider label="Quests" />
          <QuestsSection />
          <SectionDivider label="Chronicle" />
          <JourneySection reducedMotion={reducedMotion} />
          <SectionDivider label="Archive" />
          <GitHubSection />
          <SectionDivider label="Seal" />
          <ContactSection onReplayIntro={replayIntro} />
        </main>
      </div>
    </MotionConfig>
  )
}
