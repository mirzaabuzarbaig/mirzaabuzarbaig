import { useRef } from 'react'
import { motion, useScroll, useTransform } from 'framer-motion'
import { JOURNEY_NODES } from '../data/portfolio'

interface JourneySectionProps {
  reducedMotion: boolean
}

export function JourneySection({ reducedMotion }: JourneySectionProps) {
  const ref = useRef<HTMLDivElement>(null)
  const { scrollYProgress } = useScroll({
    target: ref,
    offset: ['start 75%', 'end 65%'],
  })
  const lineScale = useTransform(scrollYProgress, [0, 1], reducedMotion ? [1, 1] : [0, 1])

  return (
    <section id="journey" className="relative scroll-mt-24 px-5 py-24 sm:px-8 lg:py-32">
      <div className="mx-auto max-w-5xl">
        {/* Heading */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.35 }}
          transition={{ duration: 0.75, ease: [0.22, 1, 0.36, 1] }}
          className="mb-16 text-center"
        >
          <p className="font-display text-[11px] tracking-[0.3em] text-[#6dc497] uppercase">
            Chapter IV
          </p>
          <h2 className="mt-2 font-display text-3xl font-semibold tracking-[0.08em] text-[#eae0c8] sm:text-4xl">
            The Journey
          </h2>
          <p className="mx-auto mt-3 max-w-xl text-sm text-[#8d9e92] sm:text-base">
            Progression across coursework, software fundamentals, shipped applications, and ongoing
            exploration.
          </p>
        </motion.div>

        {/* Magical progression timeline */}
        <div ref={ref} className="relative">
          {/* Base vertical trunk */}
          <div
            aria-hidden="true"
            className="absolute top-0 bottom-0 left-5 w-px bg-[#c4a55a]/18 md:left-1/2 md:-translate-x-1/2"
          />
          {/* Scroll-animated emerald-to-gold growth line */}
          <motion.div
            aria-hidden="true"
            style={{ scaleY: lineScale, transformOrigin: 'top center' }}
            className="absolute top-0 bottom-0 left-5 w-[2px] bg-gradient-to-b from-[#4cc38a] via-[#238b57] to-[#c4a55a] md:left-1/2 md:-translate-x-1/2"
          />

          <div className="space-y-10 md:space-y-12">
            {JOURNEY_NODES.map((node, idx) => {
              const isLeft = idx % 2 === 0
              return (
                <motion.div
                  key={node.numeral}
                  initial={{ opacity: 0, y: 24 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true, amount: 0.3 }}
                  transition={{ duration: 0.7, delay: 0.05, ease: [0.22, 1, 0.36, 1] }}
                  className={`relative grid grid-cols-1 items-center pl-14 md:grid-cols-2 md:gap-12 md:pl-0 ${
                    isLeft ? '' : ''
                  }`}
                >
                  {/* Node seal dot */}
                  <div
                    aria-hidden="true"
                    className="absolute top-6 left-5 z-10 flex h-5 w-5 -translate-x-1/2 items-center justify-center rounded-full border border-[#c4a55a] bg-[#0a140f] md:top-1/2 md:left-1/2 md:-translate-y-1/2"
                  >
                    <span className="h-2 w-2 rotate-45 bg-[#4cc38a]" />
                  </div>

                  {/* Card positioned alternating sides on desktop */}
                  <div
                    className={
                      isLeft
                        ? 'md:col-start-1 md:pr-6 md:text-right'
                        : 'md:col-start-2 md:pl-6 md:text-left'
                    }
                  >
                    <div className="leather-folio rounded-md border border-[#c4a55a]/28 p-6 transition-colors duration-300 hover:border-[#c4a55a]/60">
                      <div
                        className={`flex items-center gap-2.5 ${
                          isLeft ? 'md:justify-end' : 'md:justify-start'
                        }`}
                      >
                        <span className="font-display text-[10px] tracking-[0.26em] text-[#c4a55a] uppercase">
                          {node.numeral}
                        </span>
                        <span className="text-[#8d9e92]">·</span>
                        <span className="font-serif text-sm text-[#6dc497] italic">{node.phase}</span>
                      </div>

                      <h3 className="mt-2 font-display text-lg font-semibold tracking-[0.04em] text-[#eae0c8]">
                        {node.title}
                      </h3>
                      <p className="mt-2.5 text-sm leading-relaxed text-[#a8b6ab]">
                        {node.description}
                      </p>

                      <div
                        className={`mt-4 flex flex-wrap gap-1.5 ${
                          isLeft ? 'md:justify-end' : 'md:justify-start'
                        }`}
                      >
                        {node.tags.map((tag) => (
                          <span
                            key={tag}
                            className="rounded-sm border border-[#c4a55a]/22 bg-[#08120e] px-2 py-0.5 font-mono text-[10.5px] text-[#d6cbb2]"
                          >
                            {tag}
                          </span>
                        ))}
                      </div>
                    </div>
                  </div>
                </motion.div>
              )
            })}
          </div>
        </div>
      </div>
    </section>
  )
}
