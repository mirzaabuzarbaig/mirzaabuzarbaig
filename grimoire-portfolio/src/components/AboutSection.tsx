import { motion } from 'framer-motion'
import { GraduationCap, MapPin, Compass } from 'lucide-react'
import { PROFILE } from '../data/portfolio'
import { FiveLeafClover } from './icons/FiveLeafClover'

export function AboutSection() {
  return (
    <section id="about" className="relative scroll-mt-24 px-5 py-24 sm:px-8 lg:py-32">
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
            Chapter I
          </p>
          <h2 className="mt-2 font-display text-3xl font-semibold tracking-[0.08em] text-[#eae0c8] sm:text-4xl">
            The Magician Behind the Grimoire
          </h2>
        </motion.div>

        {/* Open Leather Folio holding two antique parchment pages */}
        <motion.div
          initial={{ opacity: 0, y: 28 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.85, ease: [0.22, 1, 0.36, 1] }}
          className="leather-folio rounded-md border border-[#c4a55a]/35 p-3 sm:p-5 lg:p-6"
        >
          <div className="relative grid grid-cols-1 overflow-hidden rounded-sm lg:grid-cols-12">
            {/* Spine crease divider (desktop) */}
            <div
              aria-hidden="true"
              className="pointer-events-none absolute top-0 bottom-0 left-[58.333%] z-10 hidden w-8 -translate-x-1/2 lg:block"
              style={{
                background:
                  'linear-gradient(90deg, transparent 0%, rgba(40,28,12,0.22) 45%, rgba(28,18,6,0.38) 50%, rgba(40,28,12,0.22) 55%, transparent 100%)',
              }}
            />

            {/* Left Parchment Page — Narrative */}
            <div className="parchment-page relative p-7 text-[#211b12] sm:p-10 lg:col-span-7 lg:p-12">
              <div className="pointer-events-none absolute inset-3.5 border border-[#8b733b]/25" />
              <div className="relative">
                <div className="flex items-center gap-2.5 text-[#5a4a2a]">
                  <span className="h-px w-8 bg-[#8b733b]/60" />
                  <span className="font-display text-[10px] tracking-[0.28em] uppercase">
                    Folio I · Introduction
                  </span>
                </div>

                <h3 className="mt-4 font-display text-2xl font-semibold tracking-[0.04em] text-[#1a150e] sm:text-3xl">
                  {PROFILE.name}
                </h3>

                <div className="mt-5 space-y-4 font-serif text-[19px] leading-[1.7] text-[#2b2318]">
                  {PROFILE.aboutParagraphs.map((para, idx) => (
                    <p
                      key={idx}
                      className={
                        idx === 0
                          ? 'first-letter:float-left first-letter:mr-2.5 first-letter:font-display first-letter:text-5xl first-letter:leading-[0.85] first-letter:font-semibold first-letter:text-[#174d33]'
                          : undefined
                      }
                    >
                      {para}
                    </p>
                  ))}
                </div>

                <div className="mt-8 flex items-center gap-3 border-t border-[#8b733b]/30 pt-5 text-xs text-[#4f422b]">
                  <FiveLeafClover className="h-5 w-5" fillColor="#1e6b45" strokeColor="#8b733b" />
                  <span className="font-serif text-base italic">
                    Committed to learning deeply and building software with purpose.
                  </span>
                </div>
              </div>
            </div>

            {/* Right Parchment Page — Dossier Ledger */}
            <div className="parchment-page relative border-t border-[#8b733b]/35 p-7 text-[#211b12] sm:p-10 lg:col-span-5 lg:border-t-0 lg:p-12">
              <div className="pointer-events-none absolute inset-3.5 border border-[#8b733b]/25" />
              <div className="relative flex h-full flex-col justify-between gap-7">
                <div>
                  <span className="font-display text-[10px] tracking-[0.28em] text-[#5a4a2a] uppercase">
                    Folio II · Registry
                  </span>

                  <div className="mt-5 space-y-4">
                    <div className="flex items-start gap-3 border-b border-[#8b733b]/25 pb-3.5">
                      <GraduationCap className="mt-0.5 h-5 w-5 shrink-0 text-[#1d6440]" />
                      <div>
                        <p className="font-display text-[10px] tracking-[0.2em] text-[#6a5735] uppercase">
                          Education
                        </p>
                        <p className="mt-0.5 text-sm font-semibold text-[#1d170f]">
                          {PROFILE.education}
                        </p>
                        <p className="text-xs text-[#4c3f28]">{PROFILE.college}</p>
                      </div>
                    </div>

                    <div className="flex items-start gap-3 border-b border-[#8b733b]/25 pb-3.5">
                      <MapPin className="mt-0.5 h-5 w-5 shrink-0 text-[#1d6440]" />
                      <div>
                        <p className="font-display text-[10px] tracking-[0.2em] text-[#6a5735] uppercase">
                          Origin
                        </p>
                        <p className="mt-0.5 text-sm font-semibold text-[#1d170f]">
                          {PROFILE.location}
                        </p>
                      </div>
                    </div>

                    <div className="flex items-start gap-3">
                      <Compass className="mt-0.5 h-5 w-5 shrink-0 text-[#1d6440]" />
                      <div>
                        <p className="font-display text-[10px] tracking-[0.2em] text-[#6a5735] uppercase">
                          Current Interests
                        </p>
                        <ul className="mt-2 space-y-1.5 text-sm text-[#2c2317]">
                          {PROFILE.interests.map((item) => (
                            <li key={item} className="flex items-center gap-2">
                              <span className="h-1.5 w-1.5 rotate-45 bg-[#238b57]" />
                              <span>{item}</span>
                            </li>
                          ))}
                        </ul>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Decorative wax stamp mark */}
                <div className="flex items-center justify-between pt-2">
                  <span className="font-mono text-[10px] tracking-[0.14em] text-[#6c5a37] uppercase">
                    Page 01 / 02
                  </span>
                  <div className="flex h-12 w-12 items-center justify-center rounded-full border border-[#8b733b]/55 bg-[#133526] shadow-inner">
                    <FiveLeafClover className="h-7 w-7" fillColor="#2a9d65" strokeColor="#dfc584" />
                  </div>
                </div>
              </div>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  )
}
