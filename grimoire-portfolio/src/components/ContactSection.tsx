import { useState } from 'react'
import { motion } from 'framer-motion'
import { Check, Copy, Github, Mail, MessageSquare, RotateCcw } from 'lucide-react'
import closingArt from '../assets/closing-grimoire.jpg'
import { PROFILE } from '../data/portfolio'
import { FiveLeafClover } from './icons/FiveLeafClover'
import { soundEngine } from '../utils/soundEngine'

interface ContactSectionProps {
  onReplayIntro: () => void
}

export function ContactSection({ onReplayIntro }: ContactSectionProps) {
  const [copied, setCopied] = useState(false)
  const [bookOpened, setBookOpened] = useState(false)

  const copyGitHub = async () => {
    try {
      await navigator.clipboard.writeText(PROFILE.githubUrl)
      soundEngine.playChime()
      setCopied(true)
      window.setTimeout(() => setCopied(false), 2200)
    } catch {
      // Clipboard unavailable in restricted contexts — silently ignore
    }
  }

  return (
    <section id="contact" className="relative scroll-mt-24 px-5 pt-20 pb-14 sm:px-8 lg:pt-28">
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
            Final Page
          </p>
          <h2 className="mt-2 font-display text-3xl font-semibold tracking-[0.08em] text-[#eae0c8] sm:text-4xl">
            Open the Grimoire
          </h2>
        </motion.div>

        {/* Closing cinematic Grimoire spread */}
        <motion.div
          initial={{ opacity: 0, y: 28 }}
          whileInView={{ opacity: 1, y: 0 }}
          onViewportEnter={() => setBookOpened(true)}
          viewport={{ once: true, amount: 0.25 }}
          transition={{ duration: 0.85, ease: [0.22, 1, 0.36, 1] }}
          className="relative overflow-hidden rounded-md border border-[#c4a55a]/38 bg-[#080e0b]"
        >
          {/* Painted atmospheric backdrop */}
          <img
            src={closingArt}
            alt="Closed ancient forest-green grimoire resting beside a flickering brass candle and emerald wax seal"
            className={`absolute inset-0 h-full w-full object-cover object-right transition-transform duration-[1800ms] ${
              bookOpened ? 'scale-100 opacity-55' : 'scale-105 opacity-30'
            }`}
          />
          <div
            className="absolute inset-0"
            style={{
              background:
                'linear-gradient(95deg, rgba(6,10,8,0.96) 0%, rgba(8,14,11,0.9) 48%, rgba(8,14,11,0.48) 100%)',
            }}
          />

          <div className="relative z-10 p-8 sm:p-12 lg:p-14">
            <div className="max-w-xl">
              <div className="flex items-center gap-3">
                <FiveLeafClover className="h-8 w-8" fillColor="#238b57" strokeColor="#c4a55a" glow />
                <span className="font-display text-[10px] tracking-[0.28em] text-[#c4a55a] uppercase">
                  The Clover Seal
                </span>
              </div>

              <h3 className="mt-5 font-display text-2xl leading-snug font-semibold tracking-[0.06em] text-[#eae0c8] sm:text-3xl">
                Let&rsquo;s build something thoughtful together.
              </h3>

              <p className="mt-4 font-serif text-xl leading-relaxed text-[#bcc6be] italic">
                Whether you want to talk about software engineering, full-stack systems, AI
                applications, or collaborating on a project, the archive is open.
              </p>

              {/* Contact actions */}
              <div className="mt-8 flex flex-wrap items-center gap-3.5">
                <a
                  href={PROFILE.githubUrl}
                  target="_blank"
                  rel="noreferrer"
                  className="inline-flex items-center gap-2 rounded-sm border border-[#c4a55a]/80 bg-[#132c20] px-5 py-3 font-display text-xs tracking-[0.18em] text-[#eae0c8] uppercase transition hover:border-[#dfc584] hover:bg-[#1b3d2d] hover:shadow-[0_0_24px_rgba(42,157,101,0.28)]"
                >
                  <Github className="h-4 w-4 text-[#c4a55a]" />
                  <span>GitHub Profile</span>
                </a>

                <a
                  href={PROFILE.githubIssueUrl}
                  target="_blank"
                  rel="noreferrer"
                  className="inline-flex items-center gap-2 rounded-sm border border-[#3ea873]/55 bg-[#0a1a12]/80 px-5 py-3 font-display text-xs tracking-[0.18em] text-[#6dc497] uppercase transition hover:border-[#6dc497] hover:text-[#eae0c8]"
                >
                  <MessageSquare className="h-4 w-4" />
                  <span>Say Hello</span>
                </a>

                {PROFILE.contactEmail && (
                  <a
                    href={`mailto:${PROFILE.contactEmail}`}
                    className="inline-flex items-center gap-2 rounded-sm border border-[#c4a55a]/35 bg-[#0b1510]/70 px-5 py-3 font-display text-xs tracking-[0.18em] text-[#dfd0ae] uppercase transition hover:border-[#c4a55a]"
                  >
                    <Mail className="h-4 w-4 text-[#c4a55a]" />
                    <span>Email</span>
                  </a>
                )}

                <button
                  type="button"
                  onClick={() => void copyGitHub()}
                  className="inline-flex cursor-pointer items-center gap-1.5 rounded-sm border border-[#c4a55a]/25 px-3.5 py-3 font-mono text-[11px] text-[#b7c4ba] transition hover:border-[#c4a55a]/60 hover:text-[#eae0c8]"
                >
                  {copied ? (
                    <>
                      <Check className="h-3.5 w-3.5 text-[#4cc38a]" />
                      <span>Copied</span>
                    </>
                  ) : (
                    <>
                      <Copy className="h-3.5 w-3.5" />
                      <span>Copy URL</span>
                    </>
                  )}
                </button>
              </div>
            </div>
          </div>
        </motion.div>

        {/* Minimal dignified footer */}
        <footer className="mt-14 flex flex-col items-center justify-between gap-4 border-t border-[#c4a55a]/18 pt-7 text-xs text-[#8d9e92] sm:flex-row">
          <div className="flex items-center gap-2.5">
            <FiveLeafClover className="h-5 w-5" fillColor="#1e6f47" strokeColor="#c4a55a" />
            <span className="font-display tracking-[0.18em] text-[#d6cbb2] uppercase">
              {PROFILE.displayName}
            </span>
          </div>

          <p className="font-serif text-base text-[#9fb0a3] italic">
            The journey has just begun.
          </p>

          <button
            type="button"
            onClick={onReplayIntro}
            className="inline-flex cursor-pointer items-center gap-1.5 font-display text-[10px] tracking-[0.2em] text-[#c4a55a]/85 uppercase transition hover:text-[#eae0c8]"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            <span>Replay Intro</span>
          </button>
        </footer>
      </div>
    </section>
  )
}
