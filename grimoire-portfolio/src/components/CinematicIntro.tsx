import { useEffect, useState } from 'react'
import { AnimatePresence, motion } from 'framer-motion'
import { FiveLeafClover } from './icons/FiveLeafClover'
import { RuneCircle } from './icons/RuneCircle'
import { soundEngine } from '../utils/soundEngine'

interface CinematicIntroProps {
  onComplete: () => void
  reducedMotion: boolean
}

type Stage = 'summon' | 'open' | 'reveal' | 'fade'

/**
 * Unforgettable yet brisk (~4.1s) cinematic intro sequence:
 * 1. Dark atmospheric canvas + floating runes
 * 2. Ancient leather Grimoire appears
 * 3. Front cover opens in 3D perspective
 * 4. Five-leaf clover emblem + restrained emerald energy wave expand
 * 5. "EVERY DEVELOPER HAS A GRIMOIRE."
 * 6. Smooth handoff to the Hero page (with Skip button at all times)
 */
export function CinematicIntro({ onComplete, reducedMotion }: CinematicIntroProps) {
  const [stage, setStage] = useState<Stage>('summon')

  useEffect(() => {
    if (reducedMotion) {
      const t = window.setTimeout(onComplete, 900)
      return () => window.clearTimeout(t)
    }
    const timers = [
      window.setTimeout(() => {
        setStage('open')
        soundEngine.playPageTurn()
      }, 900),
      window.setTimeout(() => {
        setStage('reveal')
        soundEngine.playChime()
      }, 1750),
      window.setTimeout(() => setStage('fade'), 3450),
      window.setTimeout(onComplete, 4150),
    ]
    return () => timers.forEach(window.clearTimeout)
  }, [onComplete, reducedMotion])

  return (
    <motion.div
      role="dialog"
      aria-label="Opening Grimoire intro"
      initial={{ opacity: 1 }}
      animate={{ opacity: stage === 'fade' ? 0 : 1 }}
      transition={{ duration: 0.7, ease: [0.22, 1, 0.36, 1] }}
      className="fixed inset-0 z-50 flex flex-col items-center justify-center overflow-hidden bg-[#050807]"
    >
      {/* Subtle rotating arcane circle behind book */}
      <motion.div
        initial={{ opacity: 0, scale: 0.75 }}
        animate={{
          opacity: stage === 'summon' ? 0.35 : stage === 'open' ? 0.6 : 0.85,
          scale: stage === 'reveal' ? 1.15 : 1,
        }}
        transition={{ duration: 1.4, ease: 'easeOut' }}
        className="pointer-events-none absolute"
      >
        <RuneCircle className="h-[340px] w-[340px] sm:h-[460px] sm:w-[460px]" spin={!reducedMotion} />
      </motion.div>

      {/* Emerald energy wave spreading across viewport upon reveal */}
      <AnimatePresence>
        {(stage === 'reveal' || stage === 'fade') && !reducedMotion && (
          <motion.div
            key="wave"
            initial={{ opacity: 0.55, scale: 0.15 }}
            animate={{ opacity: 0, scale: 2.8 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 1.5, ease: [0.16, 1, 0.3, 1] }}
            className="pointer-events-none absolute h-[420px] w-[420px] rounded-full"
            style={{
              background:
                'radial-gradient(circle, rgba(62,168,115,0.42) 0%, rgba(35,139,87,0.18) 38%, transparent 70%)',
            }}
          />
        )}
      </AnimatePresence>

      {/* 3D Ancient Grimoire — gently shifts right as cover opens so full spread stays centered */}
      <motion.div
        initial={{ opacity: 0, y: 24, scale: 0.88, x: 0 }}
        animate={{
          opacity: stage === 'fade' ? 0 : 1,
          y: stage === 'reveal' ? -16 : 0,
          scale: stage === 'reveal' ? 0.94 : 1,
          x: stage === 'summon' ? 0 : '46%',
        }}
        transition={{ duration: 0.95, ease: [0.22, 1, 0.36, 1] }}
        className="perspective-1600 relative z-10 h-56 w-44 sm:h-64 sm:w-52"
      >
        <div className="preserve-3d relative h-full w-full">
          {/* Open parchment right page revealed underneath */}
          <div className="parchment-page absolute inset-0 flex flex-col items-center justify-center rounded-r-md border border-[#8b733b]/70 p-4">
            <motion.div
              initial={{ opacity: 0, scale: 0.7 }}
              animate={{
                opacity: stage === 'open' || stage === 'reveal' || stage === 'fade' ? 1 : 0,
                scale: stage === 'reveal' ? 1.08 : 1,
              }}
              transition={{ duration: 0.75, ease: [0.22, 1, 0.36, 1] }}
            >
              <FiveLeafClover
                className="h-20 w-20 sm:h-24 sm:w-24"
                animated={stage === 'open' || stage === 'reveal'}
                fillColor="#1e7a4e"
                strokeColor="#8b733b"
                glow
              />
            </motion.div>
            <div className="mt-3 h-px w-20 bg-[#8b733b]/45" />
            <span className="mt-2 font-display text-[9px] tracking-[0.28em] text-[#4c3e26]">
              CLOVER ARCHIVE
            </span>
          </div>

          {/* Left leather book cover swinging open */}
          <motion.div
            initial={{ rotateY: 0 }}
            animate={{ rotateY: stage === 'summon' ? 0 : -158 }}
            transition={{ duration: 1.05, ease: [0.22, 1, 0.36, 1] }}
            style={{ transformOrigin: 'left center' }}
            className="preserve-3d absolute inset-0 z-20"
          >
            {/* Front Cover */}
            <div className="backface-hidden leather-folio absolute inset-0 flex flex-col items-center justify-center rounded-r-md border border-[#c4a55a]/55">
              <div className="pointer-events-none absolute inset-2.5 rounded-sm border border-[#c4a55a]/30" />
              <div className="pointer-events-none absolute top-2 left-2 h-3 w-3 border-t-2 border-l-2 border-[#c4a55a]/80" />
              <div className="pointer-events-none absolute top-2 right-2 h-3 w-3 border-t-2 border-r-2 border-[#c4a55a]/80" />
              <div className="pointer-events-none absolute bottom-2 left-2 h-3 w-3 border-b-2 border-l-2 border-[#c4a55a]/80" />
              <div className="pointer-events-none absolute right-2 bottom-2 h-3 w-3 border-r-2 border-b-2 border-[#c4a55a]/80" />
              <FiveLeafClover className="h-20 w-20" fillColor="#1b5c3d" strokeColor="#c4a55a" />
              <span className="mt-4 font-display text-[9px] tracking-[0.3em] text-[#c4a55a]/85">
                GRIMOIRE
              </span>
            </div>

            {/* Inner Left Cover / Page back */}
            <div
              className="backface-hidden parchment-page absolute inset-0 rounded-l-md border border-[#8b733b]/60"
              style={{ transform: 'rotateY(180deg)' }}
            />
          </motion.div>
        </div>
      </motion.div>

      {/* Reveal headline */}
      <motion.div
        initial={{ opacity: 0, y: 18 }}
        animate={{
          opacity: stage === 'reveal' || reducedMotion ? 1 : 0,
          y: stage === 'reveal' || reducedMotion ? 0 : 18,
        }}
        transition={{ duration: 0.75, ease: [0.22, 1, 0.36, 1] }}
        className="relative z-10 mt-10 px-6 text-center"
      >
        <p className="font-display text-lg tracking-[0.26em] text-[#eae0c8] sm:text-2xl">
          EVERY DEVELOPER HAS A GRIMOIRE.
        </p>
        <div className="gold-rule mx-auto mt-3 h-px w-48" />
      </motion.div>

      {/* Always-available Skip Intro button */}
      <button
        type="button"
        onClick={onComplete}
        className="absolute right-6 bottom-6 z-20 cursor-pointer rounded-sm border border-[#c4a55a]/40 bg-[#0b1510]/80 px-4 py-2 font-display text-[11px] tracking-[0.2em] text-[#dfd0ae] uppercase backdrop-blur-sm transition hover:border-[#c4a55a] hover:text-[#f5ebd4] focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a]"
      >
        Skip Intro &rarr;
      </button>
    </motion.div>
  )
}
