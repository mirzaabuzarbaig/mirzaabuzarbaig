import { motion } from 'framer-motion'
import { FiveLeafClover } from './icons/FiveLeafClover'

interface SectionDividerProps {
  label?: string
}

export function SectionDivider({ label }: SectionDividerProps) {
  return (
    <motion.div
      initial={{ opacity: 0, scaleX: 0.92 }}
      whileInView={{ opacity: 1, scaleX: 1 }}
      viewport={{ once: true, amount: 0.5 }}
      transition={{ duration: 0.8, ease: [0.22, 1, 0.36, 1] }}
      className="mx-auto my-4 flex max-w-5xl items-center gap-4 px-6"
      aria-hidden="true"
    >
      <div className="h-px flex-1 bg-gradient-to-r from-transparent via-[#c4a55a]/45 to-[#c4a55a]/75" />
      <div className="flex items-center gap-2.5">
        <span className="h-1 w-1 rounded-full bg-[#c4a55a]/70" />
        <FiveLeafClover className="h-6 w-6" fillColor="#238b57" strokeColor="#c4a55a" />
        {label && (
          <span className="font-display text-[10px] tracking-[0.28em] text-[#c4a55a]/80 uppercase">
            {label}
          </span>
        )}
        <span className="h-1 w-1 rounded-full bg-[#c4a55a]/70" />
      </div>
      <div className="h-px flex-1 bg-gradient-to-l from-transparent via-[#c4a55a]/45 to-[#c4a55a]/75" />
    </motion.div>
  )
}
