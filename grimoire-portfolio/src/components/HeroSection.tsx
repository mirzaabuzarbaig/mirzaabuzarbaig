import { useRef } from 'react'
import { motion, useScroll, useTransform } from 'framer-motion'
import { ArrowDown, BookOpen, ScrollText } from 'lucide-react'
import heroBackdrop from '../assets/hero-grimoire.jpg'
import { PROFILE } from '../data/portfolio'
import { FiveLeafClover } from './icons/FiveLeafClover'
import { RuneCircle } from './icons/RuneCircle'
import { soundEngine } from '../utils/soundEngine'

interface HeroSectionProps {
  reducedMotion: boolean
  ready: boolean
}

export function HeroSection({ reducedMotion, ready }: HeroSectionProps) {
  const sectionRef = useRef<HTMLElement>(null)
  const { scrollYProgress } = useScroll({
    target: sectionRef,
    offset: ['start start', 'end start'],
  })

  const bgY = useTransform(scrollYProgress, [0, 1], reducedMotion ? ['0%', '0%'] : ['0%', '14%'])
  const bgScale = useTransform(scrollYProgress, [0, 1], reducedMotion ? [1, 1] : [1.02, 1.1])
  const contentY = useTransform(scrollYProgress, [0, 1], reducedMotion ? [0, 0] : [0, 56])
  const contentOpacity = useTransform(scrollYProgress, [0, 0.78], reducedMotion ? [1, 1] : [1, 0])

  const scrollTo = (id: string) => {
    soundEngine.playChime()
    const el = document.getElementById(id)
    if (el) el.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth' })
  }

  return (
    <section
      id="home"
      ref={sectionRef}
      className="relative flex min-h-[100svh] max-h-[1040px] w-full items-center overflow-hidden bg-[#060908] pt-20 pb-20 sm:pt-24"
    >
      {/* Parallax hand-painted five-leaf Grimoire backdrop */}
      <motion.div
        style={{ y: bgY, scale: bgScale }}
        className="pointer-events-none absolute inset-0"
      >
        <img
          src={heroBackdrop}
          alt="Ancient forest-green Grimoire embossed with a gold five-leaf clover floating above a mossy stone altar inside a moonlit gothic sanctuary"
          className="h-full w-full object-cover object-[76%_35%] sm:object-[68%_center]"
        />
        {/* Extra mobile readability scrim so typography never fights the book cover */}
        <div className="absolute inset-0 bg-[#060908]/62 sm:hidden" />
        {/* Left-edge deep void scrim for pristine legibility on desktop and mobile */}
        <div
          className="absolute inset-0"
          style={{
            background:
              'linear-gradient(92deg, rgba(6,9,8,0.96) 0%, rgba(6,9,8,0.88) 40%, rgba(6,9,8,0.46) 66%, rgba(6,9,8,0.24) 100%)',
          }}
        />
        <div
          className="absolute inset-0"
          style={{
            background:
              'linear-gradient(180deg, rgba(6,9,8,0.58) 0%, rgba(6,9,8,0) 24%, rgba(6,9,8,0) 68%, rgba(6,9,8,1) 100%)',
          }}
        />
      </motion.div>

      {/* Faint ambient arcane circle tucked softly behind the right focal area */}
      <div className="pointer-events-none absolute top-1/2 right-[8%] hidden -translate-y-1/2 opacity-30 lg:block">
        <RuneCircle className="h-[460px] w-[460px]" spin={!reducedMotion} />
      </div>

      {/* Subtle gold manuscript corner border frame */}
      <div className="pointer-events-none absolute inset-4 hidden rounded-sm border border-[#c4a55a]/14 sm:block" />

      {/* Main foreground content */}
      <motion.div
        style={{ y: contentY, opacity: contentOpacity }}
        className="relative z-20 mx-auto w-full max-w-7xl px-6 sm:px-10 lg:px-12"
      >
        <div className="max-w-2xl">
          {/* Eyebrow */}
          <motion.div
            initial={{ opacity: 0, y: 12 }}
            animate={ready ? { opacity: 1, y: 0 } : { opacity: 0, y: 12 }}
            transition={{ duration: 0.55, delay: 0.05, ease: [0.22, 1, 0.36, 1] }}
            className="mb-4 flex items-center gap-2.5 sm:mb-5 sm:gap-3"
          >
            <FiveLeafClover className="h-5 w-5 sm:h-6 sm:w-6" fillColor="#238b57" strokeColor="#c4a55a" glow />
            <span className="font-display text-[10px] tracking-[0.26em] text-[#6dc497] uppercase sm:text-xs sm:tracking-[0.3em]">
              Personal Developer Grimoire
            </span>
          </motion.div>

          {/* Animated Name Reveal */}
          <motion.h1
            initial={{ opacity: 0, y: 18 }}
            animate={ready ? { opacity: 1, y: 0 } : { opacity: 0, y: 18 }}
            transition={{ duration: 0.7, delay: 0.14, ease: [0.22, 1, 0.36, 1] }}
            className="font-display text-[32px] leading-[1.1] font-semibold tracking-[0.07em] text-[#eae0c8] sm:text-5xl sm:tracking-[0.09em] md:text-6xl lg:text-[64px]"
          >
            <span className="block">{PROFILE.displayName.split(' ').slice(0, 2).join(' ')}</span>
            <span className="mt-1 block text-[#dfc584]">
              {PROFILE.displayName.split(' ').slice(2).join(' ')}
            </span>
          </motion.h1>

          {/* Fine antique gold accent line */}
          <motion.div
            initial={{ scaleX: 0, opacity: 0 }}
            animate={ready ? { scaleX: 1, opacity: 1 } : { scaleX: 0, opacity: 0 }}
            transition={{ duration: 0.65, delay: 0.28, ease: [0.22, 1, 0.36, 1] }}
            style={{ transformOrigin: 'left center' }}
            className="my-5 flex items-center gap-3 sm:my-6"
          >
            <span className="h-px w-20 bg-[#c4a55a] sm:w-24" />
            <span className="h-1.5 w-1.5 rotate-45 bg-[#4cc38a]" />
            <span className="h-px w-10 bg-[#c4a55a]/45 sm:w-12" />
          </motion.div>

          {/* Role Line */}
          <motion.p
            initial={{ opacity: 0, y: 14 }}
            animate={ready ? { opacity: 1, y: 0 } : { opacity: 0, y: 14 }}
            transition={{ duration: 0.6, delay: 0.34, ease: [0.22, 1, 0.36, 1] }}
            className="font-display text-xs tracking-[0.16em] text-[#dfd0ae] uppercase sm:text-base sm:tracking-[0.18em]"
          >
            {PROFILE.roleLine}
          </motion.p>

          {/* Supporting poetic line */}
          <motion.p
            initial={{ opacity: 0, y: 14 }}
            animate={ready ? { opacity: 1, y: 0 } : { opacity: 0, y: 14 }}
            transition={{ duration: 0.65, delay: 0.44, ease: [0.22, 1, 0.36, 1] }}
            className="mt-4 max-w-xl font-serif text-lg leading-relaxed text-[#c6d0c7] italic sm:text-2xl"
          >
            &ldquo;{PROFILE.supportingLine}&rdquo;
          </motion.p>

          {/* Dual CTAs */}
          <motion.div
            initial={{ opacity: 0, y: 16 }}
            animate={ready ? { opacity: 1, y: 0 } : { opacity: 0, y: 16 }}
            transition={{ duration: 0.65, delay: 0.56, ease: [0.22, 1, 0.36, 1] }}
            className="mt-7 flex flex-col items-stretch gap-3 sm:mt-9 sm:flex-row sm:flex-wrap sm:items-center sm:gap-4"
          >
            <button
              type="button"
              onClick={() => scrollTo('about')}
              className="group relative inline-flex cursor-pointer items-center justify-center gap-2.5 overflow-hidden rounded-sm border border-[#c4a55a]/80 bg-[#122a1f] px-6 py-3.5 font-display text-xs tracking-[0.2em] text-[#eae0c8] uppercase transition-all duration-300 hover:border-[#dfc584] hover:bg-[#193b2b] hover:shadow-[0_0_28px_rgba(42,157,101,0.28)] focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a]"
            >
              <BookOpen className="h-4 w-4 text-[#c4a55a] transition-transform duration-300 group-hover:scale-110" />
              <span>Explore My Grimoire</span>
            </button>

            <button
              type="button"
              onClick={() => scrollTo('quests')}
              className="group inline-flex cursor-pointer items-center justify-center gap-2.5 rounded-sm border border-[#c4a55a]/35 bg-[#08100c]/60 px-6 py-3.5 font-display text-xs tracking-[0.2em] text-[#dfd0ae] uppercase backdrop-blur-sm transition-all duration-300 hover:border-[#4cc38a]/70 hover:bg-[#0e1f18]/85 hover:text-[#f5ebd4] focus:outline-none focus-visible:ring-2 focus-visible:ring-[#4cc38a]"
            >
              <ScrollText className="h-4 w-4 text-[#4cc38a] transition-transform duration-300 group-hover:scale-110" />
              <span>View My Projects</span>
            </button>
          </motion.div>

          {/* Subtle education footer note */}
          <motion.p
            initial={{ opacity: 0 }}
            animate={ready ? { opacity: 1 } : { opacity: 0 }}
            transition={{ duration: 0.7, delay: 0.72 }}
            className="mt-7 font-mono text-[10.5px] leading-relaxed tracking-[0.09em] text-[#96a69a] sm:mt-8 sm:text-[11px] sm:tracking-[0.12em]"
          >
            {PROFILE.education} · {PROFILE.college}
          </motion.p>
        </div>
      </motion.div>

      {/* Animated scroll indicator */}
      <motion.button
        type="button"
        onClick={() => scrollTo('about')}
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1.15, duration: 0.8 }}
        aria-label="Scroll to About section"
        className="absolute bottom-7 left-1/2 z-20 flex -translate-x-1/2 cursor-pointer flex-col items-center gap-2 text-[#c4a55a]/75 transition hover:text-[#eae0c8]"
      >
        <span className="font-display text-[9px] tracking-[0.3em] uppercase">Scroll</span>
        <motion.span
          animate={reducedMotion ? undefined : { y: [0, 6, 0] }}
          transition={{ duration: 2.2, repeat: Infinity, ease: 'easeInOut' }}
        >
          <ArrowDown className="h-4 w-4" />
        </motion.span>
      </motion.button>
    </section>
  )
}
