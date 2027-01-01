import { useEffect, useState } from 'react'

interface CursorAuraProps {
  disabled?: boolean
}

/**
 * Subtle desktop-only radial emerald mana glow that gently follows the pointer.
 */
export function CursorAura({ disabled = false }: CursorAuraProps) {
  const [pos, setPos] = useState({ x: -500, y: -500, visible: false })

  useEffect(() => {
    if (disabled) return
    const isFine = window.matchMedia('(pointer: fine)').matches
    if (!isFine) return

    const onMove = (e: PointerEvent) => {
      setPos({ x: e.clientX, y: e.clientY, visible: true })
    }
    const onLeave = () => setPos((p) => ({ ...p, visible: false }))

    window.addEventListener('pointermove', onMove, { passive: true })
    document.addEventListener('pointerleave', onLeave)
    return () => {
      window.removeEventListener('pointermove', onMove)
      document.removeEventListener('pointerleave', onLeave)
    }
  }, [disabled])

  if (disabled || !pos.visible) return null

  return (
    <div
      aria-hidden="true"
      className="pointer-events-none fixed inset-0 z-20 transition-opacity duration-500"
      style={{
        background: `radial-gradient(280px circle at ${pos.x}px ${pos.y}px, rgba(42, 157, 101, 0.085), transparent 70%)`,
      }}
    />
  )
}
