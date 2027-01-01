import { useEffect, useRef } from 'react'

interface ManaCanvasProps {
  disabled?: boolean
}

interface Particle {
  x: number
  y: number
  r: number
  vy: number
  vx: number
  alpha: number
  phase: number
  color: string
}

/**
 * Lightweight HTML5 Canvas rendering drifting emerald & antique-gold dust motes
 * with subtle pointer parallax. Pauses automatically when reduced motion is active.
 */
export function ManaCanvas({ disabled = false }: ManaCanvasProps) {
  const canvasRef = useRef<HTMLCanvasElement>(null)

  useEffect(() => {
    if (disabled) return
    const canvas = canvasRef.current
    if (!canvas) return
    const ctx = canvas.getContext('2d')
    if (!ctx) return

    let rafId = 0
    let width = (canvas.width = window.innerWidth)
    let height = (canvas.height = window.innerHeight)
    const count = Math.min(54, Math.max(24, Math.floor((width * height) / 28000)))

    const colors = ['#4cc38a', '#2a9d65', '#c4a55a', '#e0c987']
    const particles: Particle[] = Array.from({ length: count }, () => ({
      x: Math.random() * width,
      y: Math.random() * height,
      r: 0.7 + Math.random() * 1.9,
      vy: -(0.14 + Math.random() * 0.32),
      vx: (Math.random() - 0.5) * 0.18,
      alpha: 0.18 + Math.random() * 0.45,
      phase: Math.random() * Math.PI * 2,
      color: colors[Math.floor(Math.random() * colors.length)],
    }))

    let mouseX = 0
    let mouseY = 0
    const onResize = () => {
      width = canvas.width = window.innerWidth
      height = canvas.height = window.innerHeight
    }
    const onMove = (e: PointerEvent) => {
      mouseX = (e.clientX / width - 0.5) * 2
      mouseY = (e.clientY / height - 0.5) * 2
    }

    window.addEventListener('resize', onResize, { passive: true })
    window.addEventListener('pointermove', onMove, { passive: true })

    let t = 0
    const tick = () => {
      t += 0.012
      ctx.clearRect(0, 0, width, height)

      for (const p of particles) {
        p.y += p.vy
        p.x += p.vx + Math.sin(t + p.phase) * 0.12
        if (p.y < -10) {
          p.y = height + 10
          p.x = Math.random() * width
        }
        if (p.x < -10) p.x = width + 10
        if (p.x > width + 10) p.x = -10

        const twinkle = 0.65 + 0.35 * Math.sin(t * 1.8 + p.phase)
        const px = p.x + mouseX * p.r * 5
        const py = p.y + mouseY * p.r * 5

        ctx.beginPath()
        ctx.arc(px, py, p.r, 0, Math.PI * 2)
        ctx.fillStyle = p.color
        ctx.globalAlpha = p.alpha * twinkle
        ctx.fill()
      }

      ctx.globalAlpha = 1
      rafId = requestAnimationFrame(tick)
    }

    rafId = requestAnimationFrame(tick)
    return () => {
      cancelAnimationFrame(rafId)
      window.removeEventListener('resize', onResize)
      window.removeEventListener('pointermove', onMove)
    }
  }, [disabled])

  if (disabled) return null

  return (
    <canvas
      ref={canvasRef}
      className="pointer-events-none fixed inset-0 z-10 opacity-75"
      aria-hidden="true"
    />
  )
}
