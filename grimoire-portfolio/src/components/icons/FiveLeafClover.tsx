import { motion } from 'framer-motion'

interface FiveLeafCloverProps {
  className?: string
  animated?: boolean
  strokeColor?: string
  fillColor?: string
  glow?: boolean
}

/**
 * Original geometric five-leaf clover emblem with subtle stroke-draw reveal.
 */
export function FiveLeafClover({
  className = 'w-12 h-12',
  animated = false,
  strokeColor = '#c4a55a',
  fillColor = '#238b57',
  glow = false,
}: FiveLeafCloverProps) {
  const leafPath = 'M 0 0 C -11 -7 -13 -26 0 -19 C 13 -26 11 -7 0 0 Z'
  const angles = [0, 72, 144, 216, 288]

  return (
    <svg
      viewBox="0 0 80 80"
      className={className}
      fill="none"
      role="img"
      aria-label="Five-leaf clover emblem"
      style={
        glow
          ? { filter: 'drop-shadow(0 0 12px rgba(42, 157, 101, 0.45))' }
          : undefined
      }
    >
      <g transform="translate(40, 38)">
        {angles.map((deg, idx) =>
          animated ? (
            <motion.path
              key={deg}
              d={leafPath}
              transform={`rotate(${deg})`}
              fill={fillColor}
              fillOpacity={0.82}
              stroke={strokeColor}
              strokeWidth={1.35}
              initial={{ pathLength: 0, fillOpacity: 0 }}
              animate={{ pathLength: 1, fillOpacity: 0.82 }}
              transition={{
                duration: 0.65,
                delay: idx * 0.1,
                ease: [0.22, 1, 0.36, 1],
              }}
            />
          ) : (
            <path
              key={deg}
              d={leafPath}
              transform={`rotate(${deg})`}
              fill={fillColor}
              fillOpacity={0.82}
              stroke={strokeColor}
              strokeWidth={1.35}
            />
          ),
        )}
        {/* Delicate stem curling subtly downward */}
        <path
          d="M 0 4 Q 3 18 9 25"
          stroke={strokeColor}
          strokeWidth={1.6}
          strokeLinecap="round"
        />
        <circle cx="0" cy="0" r="3" fill="#eae0c8" />
        <circle cx="0" cy="0" r="5.5" stroke={strokeColor} strokeWidth="0.7" opacity={0.65} />
      </g>
    </svg>
  )
}
