/**
 * Original Web Audio API ambient fantasy drone & subtle grimoire SFX engine.
 * Zero external audio assets — legally clean, offline-safe, and OFF by default.
 */

class GrimoireSoundEngine {
  private ctx: AudioContext | null = null
  private masterGain: GainNode | null = null
  private droneGain: GainNode | null = null
  private enabled = false
  private droneStarted = false

  private ensureContext(): AudioContext | null {
    if (typeof window === 'undefined') return null
    if (!this.ctx) {
      const AudioCtx = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext
      if (!AudioCtx) return null
      this.ctx = new AudioCtx()
      this.masterGain = this.ctx.createGain()
      this.masterGain.gain.value = 0.0
      this.masterGain.connect(this.ctx.destination)
    }
    if (this.ctx.state === 'suspended') {
      void this.ctx.resume()
    }
    return this.ctx
  }

  private startAmbientDrone() {
    if (this.droneStarted) return
    const ctx = this.ensureContext()
    if (!ctx || !this.masterGain) return

    const filter = ctx.createBiquadFilter()
    filter.type = 'lowpass'
    filter.frequency.value = 340
    filter.Q.value = 1.2

    const droneGain = ctx.createGain()
    droneGain.gain.value = 0.16
    filter.connect(droneGain)
    droneGain.connect(this.masterGain)
    this.droneGain = droneGain

    // Subtle slow breathing filter LFO
    const lfo = ctx.createOscillator()
    const lfoGain = ctx.createGain()
    lfo.frequency.value = 0.07
    lfoGain.gain.value = 120
    lfo.connect(lfoGain)
    lfoGain.connect(filter.frequency)
    lfo.start()

    // Soft D-minor fantasy chord drone (D2, A2, F3)
    const freqs = [73.42, 110.0, 174.61]
    freqs.forEach((freq, idx) => {
      const osc = ctx.createOscillator()
      osc.type = idx === 0 ? 'sine' : 'triangle'
      osc.frequency.value = freq
      const g = ctx.createGain()
      g.gain.value = idx === 0 ? 0.36 : 0.12
      osc.connect(g)
      g.connect(filter)
      osc.start()
    })

    this.droneStarted = true
  }

  public setEnabled(next: boolean): void {
    this.enabled = next
    if (next) {
      const ctx = this.ensureContext()
      if (!ctx || !this.masterGain) return
      this.startAmbientDrone()
      const now = ctx.currentTime
      this.masterGain.gain.cancelScheduledValues(now)
      this.masterGain.gain.linearRampToValueAtTime(0.32, now + 0.9)
      if (this.droneGain) {
        this.droneGain.gain.setTargetAtTime(0.18, now, 0.5)
      }
      this.playChime()
    } else if (this.ctx && this.masterGain) {
      const now = this.ctx.currentTime
      this.masterGain.gain.cancelScheduledValues(now)
      this.masterGain.gain.linearRampToValueAtTime(0.0, now + 0.45)
    }
  }

  public isEnabled(): boolean {
    return this.enabled
  }

  public playChime(): void {
    if (!this.enabled) return
    const ctx = this.ensureContext()
    if (!ctx || !this.masterGain) return
    const now = ctx.currentTime
    // Delicate resonant arpeggio (D5 -> F5 -> A5)
    const notes = [587.33, 698.46, 880.0]
    notes.forEach((freq, idx) => {
      const osc = ctx.createOscillator()
      const gain = ctx.createGain()
      osc.type = 'sine'
      osc.frequency.setValueAtTime(freq, now + idx * 0.08)
      gain.gain.setValueAtTime(0.0001, now + idx * 0.08)
      gain.gain.exponentialRampToValueAtTime(0.06, now + idx * 0.08 + 0.04)
      gain.gain.exponentialRampToValueAtTime(0.0001, now + idx * 0.08 + 1.1)
      osc.connect(gain)
      gain.connect(this.masterGain!)
      osc.start(now + idx * 0.08)
      osc.stop(now + idx * 0.08 + 1.2)
    })
  }

  public playPageTurn(): void {
    if (!this.enabled) return
    const ctx = this.ensureContext()
    if (!ctx || !this.masterGain) return
    const now = ctx.currentTime
    const length = Math.floor(ctx.sampleRate * 0.16)
    const buffer = ctx.createBuffer(1, length, ctx.sampleRate)
    const data = buffer.getChannelData(0)
    for (let i = 0; i < length; i++) {
      data[i] = (Math.random() * 2 - 1) * (1 - i / length)
    }
    const noise = ctx.createBufferSource()
    noise.buffer = buffer

    const bp = ctx.createBiquadFilter()
    bp.type = 'bandpass'
    bp.frequency.setValueAtTime(900, now)
    bp.frequency.exponentialRampToValueAtTime(2200, now + 0.15)
    bp.Q.value = 1.8

    const gain = ctx.createGain()
    gain.gain.setValueAtTime(0.001, now)
    gain.gain.linearRampToValueAtTime(0.08, now + 0.04)
    gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.16)

    noise.connect(bp)
    bp.connect(gain)
    gain.connect(this.masterGain)
    noise.start(now)
  }
}

export const soundEngine = new GrimoireSoundEngine()
