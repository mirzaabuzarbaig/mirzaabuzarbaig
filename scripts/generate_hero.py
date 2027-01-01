"""Generate hero-banner.svg, typing-intro.svg, section-divider.svg, and footer-terminal.svg."""

from __future__ import annotations

from common import (
    esc,
    hud_corners,
    load_profile,
    load_theme,
    reduced_motion_css,
    write_svg,
)


def build_hero_banner() -> str:
    profile = load_profile()
    theme = load_theme()
    c = theme["colors"]
    f = theme["fonts"]
    name = profile["display_name"].upper()
    tagline = profile["tagline"]
    handle = profile["handle"]
    location = profile["location"].upper()
    status = profile["status"]

    # Perspective floor lines radiating from center horizon
    horizon_y = 248
    floor_lines = []
    for i in range(-9, 10):
        bx = 600 + i * 115
        tx = 600 + i * 26
        floor_lines.append(
            f'<line x1="{tx}" y1="{horizon_y}" x2="{bx}" y2="365" '
            f'stroke="{c["cyan"]}" stroke-opacity="0.16" stroke-width="1"/>'
        )
    # Horizontal scrolling depth bars on the floor
    h_bars = []
    for i in range(6):
        delay = f"-{i * 0.7:.1f}s"
        h_bars.append(
            f'<line x1="0" y1="{horizon_y}" x2="1200" y2="{horizon_y}" '
            f'stroke="{c["blue"]}" stroke-width="1.2" opacity="0">'
            f'<animate attributeName="y1" values="{horizon_y};365" dur="4.2s" begin="{delay}" repeatCount="indefinite"/>'
            f'<animate attributeName="y2" values="{horizon_y};365" dur="4.2s" begin="{delay}" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;0.38;0.14;0" dur="4.2s" begin="{delay}" repeatCount="indefinite"/>'
            f"</line>"
        )

    # Floating cyber particles
    particles = [
        (95, 78, 2.2, c["cyan"], 4.8, 0.0),
        (180, 140, 1.6, c["violet"], 6.0, 1.1),
        (270, 62, 2.0, c["blue"], 5.2, 0.6),
        (410, 52, 1.5, c["cyan"], 5.8, 2.0),
        (540, 88, 1.8, c["violet"], 4.4, 1.5),
        (720, 58, 2.1, c["cyan"], 5.5, 0.4),
        (860, 108, 1.6, c["mint"], 4.9, 2.3),
        (1040, 74, 2.3, c["violet"], 5.4, 0.9),
        (1115, 190, 1.8, c["cyan"], 4.7, 1.7),
        (68, 212, 1.7, c["blue"], 5.6, 2.6),
    ]
    particle_els = "".join(
        f'<circle cx="{px}" cy="{py}" r="{pr}" fill="{pc}" opacity="0.7" class="float">'
        f'<animate attributeName="cy" values="{py};{py - 18};{py}" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0.25;0.95;0.25" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
        f"</circle>"
        for px, py, pr, pc, dur, beg in particles
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 360" width="1200" height="360" role="img" aria-labelledby="hero-title hero-desc">
  <title id="hero-title">{esc(profile["display_name"])} — Cyberpunk Developer Banner</title>
  <desc id="hero-desc">Animated futuristic hero banner featuring {esc(profile["display_name"])}, {esc(tagline)}</desc>
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="50%" stop-color="#091126"/>
      <stop offset="100%" stop-color="#0b0920"/>
    </linearGradient>
    <radialGradient id="glowCyan" cx="18%" cy="32%" r="48%">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.24"/>
      <stop offset="55%" stop-color="{c["blue"]}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{c["bg_void"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowViolet" cx="84%" cy="38%" r="44%">
      <stop offset="0%" stop-color="{c["violet"]}" stop-opacity="0.28"/>
      <stop offset="55%" stop-color="{c["indigo"]}" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="{c["bg_void"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}"/>
      <stop offset="48%" stop-color="#7dd3fc"/>
      <stop offset="100%" stop-color="{c["violet"]}"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.85"/>
      <stop offset="50%" stop-color="{c["blue"]}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.85"/>
    </linearGradient>
    <linearGradient id="horizonGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0"/>
      <stop offset="25%" stop-color="{c["cyan"]}" stop-opacity="0.7"/>
      <stop offset="50%" stop-color="{c["blue"]}" stop-opacity="0.95"/>
      <stop offset="75%" stop-color="{c["violet"]}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="floorFade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{c["blue"]}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{c["bg_void"]}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="microGrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{c["grid_line"]}" stroke-width="0.7" opacity="0.65"/>
    </pattern>
    <filter id="neonGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="8" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="frameClip">
      <rect x="2" y="2" width="1196" height="356" rx="18"/>
    </clipPath>
  </defs>

  <style>
    .trace {{
      stroke-dasharray: 90 420;
      stroke-dashoffset: 510;
      animation: traceFlow 5.5s linear infinite;
    }}
    .trace-slow {{
      stroke-dasharray: 65 360;
      stroke-dashoffset: 425;
      animation: traceFlow 7.2s linear infinite;
    }}
    .pulse-dot {{
      animation: dotPulse 2.1s ease-in-out infinite;
    }}
    .spin-cw {{
      transform-origin: 1030px 158px;
      animation: spinCW 22s linear infinite;
    }}
    .spin-ccw {{
      transform-origin: 1030px 158px;
      animation: spinCCW 16s linear infinite;
    }}
    .glitch-cyan {{
      animation: glitchC 6.5s infinite;
    }}
    .glitch-violet {{
      animation: glitchV 6.5s infinite;
    }}
    .scanline {{
      animation: scanMove 6.8s linear infinite;
    }}
    @keyframes traceFlow {{
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes dotPulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes spinCW {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes spinCCW {{
      from {{ transform: rotate(360deg); }}
      to {{ transform: rotate(0deg); }}
    }}
    @keyframes glitchC {{
      0%, 91%, 95%, 100% {{ opacity: 0; transform: translate(0, 0); }}
      92% {{ opacity: 0.55; transform: translate(-3px, -1px); }}
      94% {{ opacity: 0.4; transform: translate(2px, 1px); }}
    }}
    @keyframes glitchV {{
      0%, 90%, 96%, 100% {{ opacity: 0; transform: translate(0, 0); }}
      91.5% {{ opacity: 0.5; transform: translate(3px, 1px); }}
      93.5% {{ opacity: 0.35; transform: translate(-2px, 0); }}
    }}
    @keyframes scanMove {{
      0% {{ transform: translateY(-40px); opacity: 0; }}
      12% {{ opacity: 0.22; }}
      88% {{ opacity: 0.16; }}
      100% {{ transform: translateY(400px); opacity: 0; }}
    }}
    {reduced_motion_css(".glitch-cyan, .glitch-violet, .scanline { opacity: 0 !important; }")}
  </style>

  <g clip-path="url(#frameClip)">
    <!-- Background -->
    <rect width="1200" height="360" fill="url(#bgGrad)"/>
    <rect width="1200" height="248" fill="url(#microGrid)"/>
    <rect width="1200" height="360" fill="url(#glowCyan)"/>
    <rect width="1200" height="360" fill="url(#glowViolet)"/>

    <!-- Synth perspective horizon grid -->
    <rect x="0" y="{horizon_y}" width="1200" height="112" fill="url(#floorFade)"/>
    <g>{"".join(floor_lines)}</g>
    <g>{"".join(h_bars)}</g>
    <rect x="0" y="{horizon_y - 1}" width="1200" height="2.2" fill="url(#horizonGrad)" filter="url(#neonGlow)"/>

    <!-- Circuit traces with traveling pulses -->
    <g fill="none" stroke-linecap="round" stroke-linejoin="round">
      <path d="M 0 64 L 185 64 L 222 100 L 395 100" stroke="{c["cyan"]}" stroke-opacity="0.16" stroke-width="1.5"/>
      <path d="M 0 64 L 185 64 L 222 100 L 395 100" stroke="{c["cyan"]}" stroke-width="2" class="trace"/>
      <path d="M 0 210 L 145 210 L 178 182 L 290 182" stroke="{c["violet"]}" stroke-opacity="0.18" stroke-width="1.5"/>
      <path d="M 0 210 L 145 210 L 178 182 L 290 182" stroke="{c["violet"]}" stroke-width="2" class="trace-slow"/>
      <path d="M 1200 72 L 1060 72 L 1030 100 L 895 100" stroke="{c["violet"]}" stroke-opacity="0.18" stroke-width="1.5"/>
      <path d="M 1200 72 L 1060 72 L 1030 100 L 895 100" stroke="{c["violet"]}" stroke-width="2" class="trace"/>
      <path d="M 1200 226 L 960 226 L 930 202 L 820 202" stroke="{c["blue"]}" stroke-opacity="0.2" stroke-width="1.5"/>
      <path d="M 1200 226 L 960 226 L 930 202 L 820 202" stroke="{c["cyan"]}" stroke-width="2" class="trace-slow"/>
    </g>

    <!-- Right-side Holographic Core Emblem -->
    <g transform="translate(0,0)">
      <circle cx="1030" cy="158" r="92" fill="{c["surface"]}" fill-opacity="0.32" stroke="{c["cyan"]}" stroke-opacity="0.2" stroke-width="1"/>
      <g class="spin-cw">
        <circle cx="1030" cy="158" r="82" fill="none" stroke="{c["cyan"]}" stroke-opacity="0.65" stroke-width="1.8" stroke-dasharray="18 10 4 10"/>
        <circle cx="1030" cy="76" r="3.5" fill="{c["cyan"]}" filter="url(#neonGlow)"/>
        <circle cx="1030" cy="240" r="3.5" fill="{c["violet"]}" filter="url(#neonGlow)"/>
      </g>
      <g class="spin-ccw">
        <circle cx="1030" cy="158" r="64" fill="none" stroke="{c["violet"]}" stroke-opacity="0.7" stroke-width="1.5" stroke-dasharray="28 16"/>
        <polygon points="1030,104 1077,131 1077,185 1030,212 983,185 983,131" fill="none" stroke="{c["blue"]}" stroke-opacity="0.55" stroke-width="1.5"/>
      </g>
      <!-- Inner diamond node -->
      <polygon points="1030,124 1064,158 1030,192 996,158" fill="url(#titleGrad)" fill-opacity="0.16" stroke="{c["cyan"]}" stroke-width="1.8" filter="url(#neonGlow)"/>
      <text x="1030" y="164" text-anchor="middle" font-family="{f["mono"]}" font-size="22" font-weight="700" fill="{c["text"]}" letter-spacing="1">&lt;/&gt;</text>
      <!-- Small telemetry label under core -->
      <text x="1030" y="274" text-anchor="middle" font-family="{f["mono"]}" font-size="10.5" fill="{c["cyan"]}" letter-spacing="2.4" opacity="0.88">NODE // {location}</text>
    </g>

    <!-- Floating particles -->
    {particle_els}

    <!-- Top Status HUD Bar -->
    <g transform="translate(64, 42)">
      <rect x="0" y="0" width="214" height="28" rx="14" fill="{c["surface"]}" fill-opacity="0.86" stroke="{c["cyan"]}" stroke-opacity="0.45" stroke-width="1"/>
      <circle cx="17" cy="14" r="4.5" fill="{c["mint"]}" class="pulse-dot" filter="url(#neonGlow)"/>
      <text x="30" y="18" font-family="{f["mono"]}" font-size="11" font-weight="600" fill="{c["text"]}" letter-spacing="1.6">{esc(status)}</text>
      <text x="234" y="18" font-family="{f["mono"]}" font-size="11" fill="{c["muted"]}" letter-spacing="1.8">{esc(handle)}</text>
    </g>

    <!-- Main Hero Title with subtle chromatic glitch layers -->
    <g transform="translate(64, 152)">
      <text x="0" y="0" font-family="{f["mono"]}" font-size="12" fill="{c["cyan"]}" letter-spacing="3.5" opacity="0.9">[ PROFILE.INIT :: V1.0 ]</text>

      <!-- Glitch Ghost Layers -->
      <text x="0" y="54" font-family="{f["sans"]}" font-size="56" font-weight="800" fill="{c["cyan"]}" letter-spacing="3" class="glitch-cyan">{esc(name)}</text>
      <text x="0" y="54" font-family="{f["sans"]}" font-size="56" font-weight="800" fill="{c["violet"]}" letter-spacing="3" class="glitch-violet">{esc(name)}</text>

      <!-- Primary Gradient Title -->
      <text x="0" y="54" font-family="{f["sans"]}" font-size="56" font-weight="800" fill="url(#titleGrad)" letter-spacing="3" filter="url(#softGlow)">{esc(name)}</text>

      <!-- Accent bar -->
      <rect x="0" y="70" width="120" height="3.5" rx="2" fill="{c["cyan"]}" filter="url(#neonGlow)"/>
      <rect x="128" y="70" width="52" height="3.5" rx="2" fill="{c["blue"]}"/>
      <rect x="188" y="70" width="24" height="3.5" rx="2" fill="{c["violet"]}"/>

      <!-- Tagline -->
      <text x="0" y="106" font-family="{f["mono"]}" font-size="13.5" font-weight="600" fill="{c["text_soft"]}" letter-spacing="2">{esc(tagline)}</text>
    </g>

    <!-- Bottom mini equalizer + coordinates -->
    <g transform="translate(64, 304)">
      <g transform="translate(0, 0)">
        <rect x="0" y="10" width="4" height="14" rx="2" fill="{c["cyan"]}"><animate attributeName="y" values="12;4;12" dur="1.6s" repeatCount="indefinite"/><animate attributeName="height" values="12;20;12" dur="1.6s" repeatCount="indefinite"/></rect>
        <rect x="8" y="4" width="4" height="20" rx="2" fill="{c["blue"]}"><animate attributeName="y" values="4;13;4" dur="1.2s" repeatCount="indefinite"/><animate attributeName="height" values="20;11;20" dur="1.2s" repeatCount="indefinite"/></rect>
        <rect x="16" y="7" width="4" height="17" rx="2" fill="{c["violet"]}"><animate attributeName="y" values="9;3;9" dur="1.9s" repeatCount="indefinite"/><animate attributeName="height" values="15;21;15" dur="1.9s" repeatCount="indefinite"/></rect>
        <rect x="24" y="9" width="4" height="15" rx="2" fill="{c["cyan"]}"><animate attributeName="y" values="6;14;6" dur="1.4s" repeatCount="indefinite"/><animate attributeName="height" values="18;10;18" dur="1.4s" repeatCount="indefinite"/></rect>
        <rect x="32" y="5" width="4" height="19" rx="2" fill="{c["mint"]}"><animate attributeName="y" values="11;3;11" dur="1.7s" repeatCount="indefinite"/><animate attributeName="height" values="13;21;13" dur="1.7s" repeatCount="indefinite"/></rect>
      </g>
      <text x="50" y="19" font-family="{f["mono"]}" font-size="11" fill="{c["muted"]}" letter-spacing="1.6">GITHUB.COM/{esc(profile["username"].upper())}  •  LANG: PYTHON / JAVA / TS / JS</text>
    </g>

    <!-- Animated Scanline sweep -->
    <rect x="0" y="0" width="1200" height="3" fill="{c["cyan"]}" opacity="0.2" class="scanline"/>
  </g>

  <!-- Outer neon border + HUD brackets -->
  <rect x="2" y="2" width="1196" height="356" rx="18" fill="none" stroke="url(#borderGrad)" stroke-width="1.8"/>
  {hud_corners(18, 18, 1164, 324, size=18, stroke=c["cyan"], stroke_width=2.2, opacity=0.9)}
</svg>'''


def build_typing_intro() -> str:
    profile = load_profile()
    theme = load_theme()
    c = theme["colors"]
    f = theme["fonts"]
    lines = profile["typing_lines"]
    prompt = profile["terminal_prompt"]
    n = max(1, len(lines))
    per_line = 4.2
    total_dur = per_line * n

    text_els = []
    for idx, line in enumerate(lines):
        chars = len(line)
        # Approximate pixel width in monospace 19px
        w = int(chars * 11.6) + 12
        clip_id = f"typeClip{idx}"
        t_start = idx * per_line
        # Percentages of total duration
        p_in = t_start / total_dur
        p_typed = (t_start + 1.55) / total_dur
        p_hold = (t_start + 3.45) / total_dur
        p_out = (t_start + 4.0) / total_dur
        p_end = min(1.0, (t_start + 4.18) / total_dur)

        # Build keyTimes & values for clip width and opacity
        def fmt_kt(vals: list[float]) -> str:
            return ";".join(f"{min(1.0, max(0.0, v)):.4f}" for v in vals)

        if idx == 0:
            kt_w = fmt_kt([0.0, 0.01, p_typed, p_hold, p_out, 1.0])
            val_w = f"0;0;{w};{w};0;0"
            # Reduced motion displays first line cleanly
            static_class = "primary-line"
        else:
            kt_w = fmt_kt([0.0, p_in, p_typed, p_hold, p_out, p_end, 1.0])
            val_w = f"0;0;{w};{w};0;0;0"
            static_class = "secondary-line"

        kt_cur = kt_w
        val_cur = ";".join(f"{236 + float(v):.1f}" for v in val_w.split(";"))

        text_els.append(f'''
    <clipPath id="{clip_id}">
      <rect x="234" y="10" width="{w if idx == 0 else 0}" height="44">
        <animate attributeName="width" dur="{total_dur:.2f}s" repeatCount="indefinite" keyTimes="{kt_w}" values="{val_w}"/>
      </rect>
    </clipPath>
    <g class="{static_class}">
      <text x="236" y="39" font-family="{f["mono"]}" font-size="19" font-weight="600" fill="{c["text"]}" clip-path="url(#{clip_id})">{esc(line)}</text>
      <rect x="{236 + w}" y="20" width="9" height="23" rx="1.5" fill="{c["cyan"]}" opacity="0" class="cursor-block">
        <animate attributeName="x" dur="{total_dur:.2f}s" repeatCount="indefinite" keyTimes="{kt_cur}" values="{val_cur}"/>
        <animate attributeName="opacity" dur="{total_dur:.2f}s" repeatCount="indefinite"
          keyTimes="{fmt_kt([0.0, p_in, min(1.0, p_in + 0.005), max(0.0, p_out - 0.005), p_out, 1.0]) if idx > 0 else fmt_kt([0.0, p_out, min(1.0, p_out + 0.005), 1.0])}"
          values="{'0;0;1;1;0;0' if idx > 0 else '1;1;0;0'}"/>
      </rect>
    </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 64" width="1000" height="64" role="img" aria-label="Animated typing introduction">
  <title>Typing Introduction</title>
  <desc>{esc(" | ".join(lines))}</desc>
  <defs>
    <linearGradient id="barBorder" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.8"/>
      <stop offset="50%" stop-color="{c["blue"]}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.8"/>
    </linearGradient>
    <linearGradient id="barBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["surface"]}"/>
      <stop offset="100%" stop-color="#0b1026"/>
    </linearGradient>
  </defs>
  <style>
    .cursor-block {{
      animation: blink 0.9s steps(2, start) infinite;
    }}
    @keyframes blink {{
      0%, 100% {{ fill-opacity: 1; }}
      50% {{ fill-opacity: 0.15; }}
    }}
    {reduced_motion_css(".secondary-line { display: none; } .primary-line text { clip-path: none !important; } .cursor-block { display: none; }")}
  </style>
  <rect x="1.5" y="1.5" width="997" height="61" rx="12" fill="url(#barBg)" stroke="url(#barBorder)" stroke-width="1.5"/>
  <!-- Left accent pill -->
  <rect x="12" y="14" width="4" height="36" rx="2" fill="{c["cyan"]}"/>
  <text x="28" y="39" font-family="{f["mono"]}" font-size="16" font-weight="700" fill="{c["cyan"]}">{esc(prompt)}</text>
  {"".join(text_els)}
  <circle cx="964" cy="32" r="4" fill="{c["mint"]}"/>
  <circle cx="946" cy="32" r="4" fill="{c["blue"]}"/>
  <circle cx="928" cy="32" r="4" fill="{c["violet"]}"/>
</svg>'''


def build_section_divider() -> str:
    theme = load_theme()
    c = theme["colors"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 28" width="1200" height="28" role="presentation">
  <defs>
    <linearGradient id="divLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0"/>
      <stop offset="22%" stop-color="{c["cyan"]}" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="{c["blue"]}" stop-opacity="0.85"/>
      <stop offset="78%" stop-color="{c["violet"]}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="pulseBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .beam {{
      animation: sweep 4.2s linear infinite;
    }}
    @keyframes sweep {{
      0% {{ transform: translateX(-260px); opacity: 0; }}
      15% {{ opacity: 1; }}
      85% {{ opacity: 1; }}
      100% {{ transform: translateX(1260px); opacity: 0; }}
    }}
    {reduced_motion_css(".beam { display: none; }")}
  </style>
  <rect x="0" y="13" width="1200" height="1.8" fill="url(#divLine)"/>
  <rect x="0" y="12" width="180" height="3.8" rx="2" fill="url(#pulseBeam)" class="beam"/>
  <polygon points="600,6 609,14 600,22 591,14" fill="{c["bg_void"]}" stroke="{c["cyan"]}" stroke-width="1.6"/>
  <circle cx="600" cy="14" r="2.2" fill="{c["cyan"]}"/>
  <circle cx="574" cy="14" r="2" fill="{c["blue"]}" opacity="0.7"/>
  <circle cx="626" cy="14" r="2" fill="{c["violet"]}" opacity="0.7"/>
</svg>'''


def build_footer_terminal() -> str:
    profile = load_profile()
    theme = load_theme()
    c = theme["colors"]
    f = theme["fonts"]
    prompt = profile["terminal_prompt"]
    msg = profile["footer_message"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 180" width="1200" height="180" role="img" aria-label="Futuristic terminal footer">
  <title>Terminal Footer</title>
  <desc>{esc(msg)}</desc>
  <defs>
    <linearGradient id="ftBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="100%" stop-color="#0c0920"/>
    </linearGradient>
    <linearGradient id="ftBorder" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.8"/>
      <stop offset="50%" stop-color="{c["blue"]}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.8"/>
    </linearGradient>
    <radialGradient id="ftGlow" cx="50%" cy="100%" r="55%">
      <stop offset="0%" stop-color="{c["violet"]}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{c["bg_void"]}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .cur {{ animation: blink 1s steps(2, start) infinite; }}
    .beat {{ animation: pulse 2.4s ease-in-out infinite; }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.1; }} }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.4; }} }}
    {reduced_motion_css()}
  </style>
  <rect x="2" y="2" width="1196" height="176" rx="16" fill="url(#ftBg)" stroke="url(#ftBorder)" stroke-width="1.6"/>
  <rect x="2" y="2" width="1196" height="176" rx="16" fill="url(#ftGlow)"/>

  <!-- Terminal titlebar -->
  <rect x="2" y="2" width="1196" height="36" rx="16" fill="{c["surface"]}" fill-opacity="0.85"/>
  <rect x="2" y="22" width="1196" height="16" fill="{c["surface"]}" fill-opacity="0.85"/>
  <line x1="2" y1="38" x2="1198" y2="38" stroke="{c["border"]}" stroke-width="1"/>
  <circle cx="28" cy="20" r="5" fill="{c["magenta"]}"/>
  <circle cx="46" cy="20" r="5" fill="{c["blue"]}"/>
  <circle cx="64" cy="20" r="5" fill="{c["mint"]}"/>
  <text x="600" y="24" text-anchor="middle" font-family="{f["mono"]}" font-size="11.5" fill="{c["muted"]}" letter-spacing="2">SESSION // {esc(profile["repository"].upper())} :: EOF</text>

  <!-- Terminal lines -->
  <text x="42" y="76" font-family="{f["mono"]}" font-size="14.5" fill="{c["cyan"]}" font-weight="700">{esc(prompt)}</text>
  <text x="{42 + len(prompt) * 9.2 + 10:.1f}" y="76" font-family="{f["mono"]}" font-size="14.5" fill="{c["text_soft"]}">echo &quot;{esc(msg)}&quot;</text>

  <text x="42" y="108" font-family="{f["mono"]}" font-size="16" fill="{c["text"]}" font-weight="600">&gt; {esc(msg)}</text>
  <rect x="{42 + (len(msg) + 2) * 9.7:.1f}" y="93" width="9" height="18" rx="1.5" fill="{c["cyan"]}" class="cur"/>

  <!-- Bottom telemetry bar -->
  <line x1="42" y1="130" x2="1158" y2="130" stroke="{c["border"]}" stroke-width="1"/>
  <circle cx="48" cy="153" r="4" fill="{c["mint"]}" class="beat"/>
  <text x="62" y="157" font-family="{f["mono"]}" font-size="11" fill="{c["mint"]}" letter-spacing="1.4">SYSTEM: ONLINE</text>
  <text x="250" y="157" font-family="{f["mono"]}" font-size="11" fill="{c["muted"]}" letter-spacing="1.4">THEME: CYBERPUNK_DARK</text>
  <text x="500" y="157" font-family="{f["mono"]}" font-size="11" fill="{c["muted"]}" letter-spacing="1.4">AUTO-SYNC: GITHUB ACTIONS</text>
  <text x="1158" y="157" text-anchor="end" font-family="{f["mono"]}" font-size="11" fill="{c["violet"]}" letter-spacing="1.6">NODE: {esc(profile["location"].upper())} // {esc(profile["handle"].upper())}</text>

  {hud_corners(14, 14, 1172, 152, size=12, stroke=c["cyan"], stroke_width=1.6, opacity=0.7)}
</svg>'''


def main() -> None:
    write_svg("hero-banner.svg", build_hero_banner())
    write_svg("typing-intro.svg", build_typing_intro())
    write_svg("section-divider.svg", build_section_divider())
    write_svg("footer-terminal.svg", build_footer_terminal())
    print("Generated hero-banner.svg, typing-intro.svg, section-divider.svg, footer-terminal.svg")


if __name__ == "__main__":
    main()
