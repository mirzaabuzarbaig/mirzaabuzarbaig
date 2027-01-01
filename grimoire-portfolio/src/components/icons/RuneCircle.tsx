interface RuneCircleProps {
  className?: string
  spin?: boolean
}

/**
 * Restrained antique-gold magical seal ring with geometric arcs and rune ticks.
 */
export function RuneCircle({ className = 'w-80 h-80', spin = true }: RuneCircleProps) {
  const ticks = Array.from({ length: 36 }, (_, i) => i * 10)
  const nodes = Array.from({ length: 12 }, (_, i) => i * 30)

  return (
    <svg
      viewBox="0 0 320 320"
      className={`${className} ${spin ? 'animate-slow-orbit' : ''}`}
      fill="none"
      aria-hidden="true"
    >
      <circle cx="160" cy="160" r="152" stroke="#c4a55a" strokeOpacity="0.22" strokeWidth="1" />
      <circle
        cx="160"
        cy="160"
        r="138"
        stroke="#c4a55a"
        strokeOpacity="0.34"
        strokeWidth="1"
        strokeDasharray="6 8"
      />
      <circle cx="160" cy="160" r="118" stroke="#2a9d65" strokeOpacity="0.25" strokeWidth="1" />
      <circle cx="160" cy="160" r="96" stroke="#c4a55a" strokeOpacity="0.18" strokeWidth="0.9" />

      {/* Inscribed double squares forming an 8-point medieval seal */}
      <rect
        x="76"
        y="76"
        width="168"
        height="168"
        stroke="#c4a55a"
        strokeOpacity="0.16"
        strokeWidth="0.9"
      />
      <rect
        x="76"
        y="76"
        width="168"
        height="168"
        transform="rotate(45 160 160)"
        stroke="#2a9d65"
        strokeOpacity="0.18"
        strokeWidth="0.9"
      />

      {ticks.map((deg) => (
        <line
          key={deg}
          x1="160"
          y1={deg % 30 === 0 ? 12 : 16}
          x2="160"
          y2="22"
          stroke="#c4a55a"
          strokeOpacity={deg % 30 === 0 ? 0.55 : 0.25}
          strokeWidth={deg % 30 === 0 ? 1.4 : 0.8}
          transform={`rotate(${deg} 160 160)`}
        />
      ))}

      {nodes.map((deg) => (
        <circle
          key={`n-${deg}`}
          cx="160"
          cy="42"
          r={deg % 90 === 0 ? 2.6 : 1.6}
          fill={deg % 90 === 0 ? '#4cc38a' : '#c4a55a'}
          fillOpacity={deg % 90 === 0 ? 0.7 : 0.45}
          transform={`rotate(${deg} 160 160)`}
        />
      ))}
    </svg>
  )
}
