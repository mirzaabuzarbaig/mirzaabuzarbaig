"""Generate custom vector developer-avatar.svg and identity-card.svg."""

from __future__ import annotations

import base64
from pathlib import Path

from common import (
    ASSETS_DIR,
    esc,
    hud_corners,
    load_profile,
    load_theme,
    reduced_motion_css,
    write_svg,
)


def build_developer_avatar() -> str:
    """Pure vector cyberpunk illustrated developer avatar with animated holographic HUD."""
    profile = load_profile()
    theme = load_theme()
    c = theme["colors"]
    f = theme["fonts"]
    handle = profile["handle"].upper()

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 420" width="420" height="420" role="img" aria-labelledby="av-title av-desc">
  <title id="av-title">{esc(profile["display_name"])} — Cyberpunk Developer Avatar</title>
  <desc id="av-desc">Custom vector illustrated cyberpunk developer portrait framed by animated holographic HUD rings.</desc>
  <defs>
    <radialGradient id="avBg" cx="50%" cy="45%" r="58%">
      <stop offset="0%" stop-color="#132247"/>
      <stop offset="60%" stop-color="#0a1228"/>
      <stop offset="100%" stop-color="#050814"/>
    </radialGradient>
    <radialGradient id="avAuraL" cx="22%" cy="48%" r="48%">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{c["cyan"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="avAuraR" cx="78%" cy="44%" r="46%">
      <stop offset="0%" stop-color="{c["violet"]}" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["cyan"]}"/>
      <stop offset="50%" stop-color="{c["blue"]}"/>
      <stop offset="100%" stop-color="{c["violet"]}"/>
    </linearGradient>
    <linearGradient id="hoodieGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#16213e"/>
      <stop offset="50%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#1e1538"/>
    </linearGradient>
    <linearGradient id="skinGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#c99374"/>
      <stop offset="55%" stop-color="#b27a5c"/>
      <stop offset="100%" stop-color="#8b5a44"/>
    </linearGradient>
    <linearGradient id="visorGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.88"/>
      <stop offset="48%" stop-color="{c["blue"]}" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="sheenGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <filter id="avGlow" x="-25%" y="-25%" width="150%" height="150%">
      <feGaussianBlur stdDeviation="3.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="portalClip">
      <circle cx="210" cy="204" r="144"/>
    </clipPath>
    <clipPath id="visorClip">
      <path d="M 157 180 Q 210 171 263 180 L 259 201 Q 210 212 161 201 Z"/>
    </clipPath>
    <pattern id="avGrid" width="22" height="22" patternUnits="userSpaceOnUse">
      <path d="M 22 0 L 0 0 0 22" fill="none" stroke="{c["cyan"]}" stroke-opacity="0.08" stroke-width="0.8"/>
    </pattern>
  </defs>

  <style>
    .ring-outer {{ transform-origin: 210px 204px; animation: spinCW 28s linear infinite; }}
    .ring-inner {{ transform-origin: 210px 204px; animation: spinCCW 18s linear infinite; }}
    .hover-bob {{ animation: bob 4.5s ease-in-out infinite; }}
    .led {{ animation: ledPulse 1.8s ease-in-out infinite; }}
    .sheen {{ animation: visorSweep 4.2s ease-in-out infinite; }}
    @keyframes spinCW {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes spinCCW {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
    @keyframes bob {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    @keyframes ledPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.28; }} }}
    @keyframes visorSweep {{
      0% {{ transform: translateX(-85px) skewX(-18deg); opacity: 0; }}
      20% {{ opacity: 0.85; }}
      65% {{ transform: translateX(120px) skewX(-18deg); opacity: 0; }}
      100% {{ transform: translateX(120px) skewX(-18deg); opacity: 0; }}
    }}
    {reduced_motion_css(".sheen { display: none; }")}
  </style>

  <!-- Outer card frame -->
  <rect x="4" y="4" width="412" height="412" rx="22" fill="{c["bg_void"]}" stroke="url(#ringGrad)" stroke-width="1.5" stroke-opacity="0.55"/>

  <!-- Rotating HUD rings -->
  <g class="ring-outer">
    <circle cx="210" cy="204" r="176" fill="none" stroke="{c["cyan"]}" stroke-opacity="0.32" stroke-width="1.4" stroke-dasharray="22 14 4 14"/>
    <circle cx="210" cy="28" r="4" fill="{c["cyan"]}" filter="url(#avGlow)"/>
    <circle cx="386" cy="204" r="3.5" fill="{c["violet"]}" filter="url(#avGlow)"/>
    <circle cx="210" cy="380" r="3.5" fill="{c["blue"]}"/>
  </g>
  <g class="ring-inner">
    <circle cx="210" cy="204" r="158" fill="none" stroke="{c["violet"]}" stroke-opacity="0.48" stroke-width="1.8" stroke-dasharray="48 22 10 18"/>
    <circle cx="52" cy="204" r="3.5" fill="{c["mint"]}" filter="url(#avGlow)"/>
  </g>

  <!-- Portal portrait -->
  <circle cx="210" cy="204" r="145" fill="url(#avBg)" stroke="url(#ringGrad)" stroke-width="2.6" filter="url(#avGlow)"/>
  <g clip-path="url(#portalClip)">
    <rect x="65" y="60" width="290" height="290" fill="url(#avGrid)"/>
    <circle cx="210" cy="204" r="145" fill="url(#avAuraL)"/>
    <circle cx="210" cy="204" r="145" fill="url(#avAuraR)"/>

    <!-- Background hex halo -->
    <polygon points="210,88 292,135 292,229 210,276 128,229 128,135" fill="none" stroke="{c["cyan"]}" stroke-opacity="0.22" stroke-width="1.2"/>

    <!-- Character Bust -->
    <g class="hover-bob">
      <!-- Hoodie shoulders -->
      <path d="M 96 360 C 102 292 138 256 178 244 L 242 244 C 282 256 318 292 324 360 Z" fill="url(#hoodieGrad)" stroke="{c["cyan"]}" stroke-opacity="0.35" stroke-width="1.6"/>
      <!-- Rim highlights -->
      <path d="M 102 346 C 110 294 140 260 176 248" fill="none" stroke="{c["cyan"]}" stroke-width="2.6" opacity="0.82"/>
      <path d="M 318 346 C 310 294 280 260 244 248" fill="none" stroke="{c["violet"]}" stroke-width="2.6" opacity="0.82"/>
      <!-- Glowing hoodie seam & collar -->
      <path d="M 164 252 Q 210 292 256 252" fill="none" stroke="{c["cyan"]}" stroke-width="2.2" filter="url(#avGlow)"/>
      <line x1="188" y1="274" x2="184" y2="338" stroke="{c["cyan"]}" stroke-width="2" stroke-linecap="round" opacity="0.75"/>
      <line x1="232" y1="274" x2="236" y2="338" stroke="{c["violet"]}" stroke-width="2" stroke-linecap="round" opacity="0.75"/>
      <circle cx="184" cy="340" r="3.2" fill="{c["cyan"]}"/>
      <circle cx="236" cy="340" r="3.2" fill="{c["violet"]}"/>

      <!-- Neck -->
      <path d="M 188 228 L 188 260 Q 210 272 232 260 L 232 228 Z" fill="#98654b"/>
      <path d="M 188 232 Q 210 248 232 232 L 232 244 Q 210 260 188 244 Z" fill="#6b4231" opacity="0.48"/>

      <!-- Ears -->
      <ellipse cx="151" cy="196" rx="10" ry="16" fill="#9f6c52"/>
      <ellipse cx="269" cy="196" rx="10" ry="16" fill="#8b5a44"/>

      <!-- Headphones Band & Cups -->
      <path d="M 140 190 C 138 118 282 118 280 190" fill="none" stroke="#1e293b" stroke-width="11" stroke-linecap="round"/>
      <path d="M 140 188 C 142 126 278 126 280 188" fill="none" stroke="{c["cyan"]}" stroke-width="1.8" stroke-opacity="0.7"/>
      <!-- Left ear cup -->
      <rect x="131" y="170" width="22" height="50" rx="10" fill="#0f172a" stroke="{c["cyan"]}" stroke-width="2"/>
      <rect x="136" y="182" width="4" height="26" rx="2" fill="{c["cyan"]}" class="led" filter="url(#avGlow)"/>
      <!-- Right ear cup -->
      <rect x="267" y="170" width="22" height="50" rx="10" fill="#0f172a" stroke="{c["violet"]}" stroke-width="2"/>
      <rect x="280" y="182" width="4" height="26" rx="2" fill="{c["mint"]}" class="led" filter="url(#avGlow)"/>
      <!-- Mic boom -->
      <path d="M 144 212 Q 160 236 188 232" fill="none" stroke="#334155" stroke-width="3" stroke-linecap="round"/>
      <circle cx="190" cy="232" r="3" fill="{c["mint"]}" class="led"/>

      <!-- Head -->
      <path d="M 155 168 C 155 128 265 128 265 168 L 263 200 C 261 232 238 250 210 250 C 182 250 159 232 157 200 Z" fill="url(#skinGrad)"/>
      <!-- Left/Right face rim light -->
      <path d="M 157 170 L 158 202 C 160 225 174 240 190 246" fill="none" stroke="{c["cyan"]}" stroke-width="2.2" opacity="0.65"/>
      <path d="M 263 170 L 262 202 C 260 225 246 240 230 246" fill="none" stroke="{c["violet"]}" stroke-width="2.2" opacity="0.65"/>

      <!-- Hair silhouette -->
      <path d="M 151 174 C 148 134 176 112 212 114 C 248 116 271 134 269 174 L 262 162 C 248 148 228 146 208 152 C 188 158 170 154 158 166 Z" fill="#0d1323"/>
      <path d="M 164 138 Q 204 120 244 134" fill="none" stroke="{c["blue"]}" stroke-width="1.6" stroke-opacity="0.55"/>

      <!-- Subtle beard shadow / confident smile -->
      <path d="M 196 226 Q 210 235 224 226" fill="none" stroke="#5b3426" stroke-width="2.6" stroke-linecap="round"/>

      <!-- Cyber Visor Glasses -->
      <path d="M 157 180 Q 210 171 263 180 L 259 201 Q 210 212 161 201 Z" fill="#091326" stroke="url(#ringGrad)" stroke-width="2.4" filter="url(#avGlow)"/>
      <g clip-path="url(#visorClip)">
        <path d="M 157 180 Q 210 171 263 180 L 259 201 Q 210 212 161 201 Z" fill="url(#visorGrad)" opacity="0.45"/>
        <!-- Visor HUD waveform / code ticks -->
        <line x1="168" y1="189" x2="196" y2="189" stroke="{c["cyan"]}" stroke-width="2" opacity="0.9"/>
        <line x1="172" y1="195" x2="188" y2="195" stroke="#ffffff" stroke-width="1.4" opacity="0.7"/>
        <polyline points="218,194 224,194 228,184 233,198 238,188 243,193 254,193" fill="none" stroke="{c["mint"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Animated glint sweep -->
        <rect x="175" y="168" width="28" height="48" fill="url(#sheenGrad)" class="sheen"/>
      </g>
    </g>
  </g>

  <!-- Corner telemetry ticks & bottom pill badge -->
  {hud_corners(18, 18, 384, 384, size=14, stroke=c["cyan"], stroke_width=1.8, opacity=0.75)}
  <g transform="translate(104, 362)">
    <rect x="0" y="0" width="212" height="32" rx="16" fill="{c["surface"]}" stroke="url(#ringGrad)" stroke-width="1.5"/>
    <circle cx="20" cy="16" r="4" fill="{c["mint"]}" class="led" filter="url(#avGlow)"/>
    <text x="114" y="20" text-anchor="middle" font-family="{f["mono"]}" font-size="11.5" font-weight="700" fill="{c["text"]}" letter-spacing="1.6">{esc(handle)}</text>
  </g>
</svg>'''


def build_identity_card() -> str:
    profile = load_profile()
    theme = load_theme()
    c = theme["colors"]
    f = theme["fonts"]
    focus = profile["focus_areas"]

    chips = []
    cx = 34
    for i, item in enumerate(focus):
        accent = [c["cyan"], c["violet"], c["blue"], c["mint"]][i % 4]
        w = max(112, len(item) * 8.4 + 28)
        chips.append(
            f'<g transform="translate({cx}, 220)">'
            f'<rect width="{w:.0f}" height="28" rx="6" fill="{c["surface_alt"]}" stroke="{accent}" stroke-opacity="0.65" stroke-width="1.2"/>'
            f'<circle cx="13" cy="14" r="3" fill="{accent}"/>'
            f'<text x="24" y="18" font-family="{f["mono"]}" font-size="11" font-weight="600" fill="{c["text"]}">{esc(item)}</text>'
            f"</g>"
        )
        cx += w + 12

    rows = [
        ("IDENTITY", profile["display_name"], c["cyan"]),
        ("HANDLE", profile["handle"], c["blue"]),
        ("ROLE", profile["role"], c["violet"]),
        ("LOCATION", f'{profile["location"]}  •  Active since Oct 2025', c["mint"]),
        ("MISSION", "Turning ideas into AI-enabled, shippable web systems", c["text_soft"]),
    ]
    row_els = []
    for idx, (label, val, col) in enumerate(rows):
        ry = 88 + idx * 26
        row_els.append(
            f'<text x="34" y="{ry}" font-family="{f["mono"]}" font-size="11.5" font-weight="700" fill="{col}" letter-spacing="1.4">{esc(label)}</text>'
            f'<text x="148" y="{ry}" font-family="{f["mono"]}" font-size="12" fill="{c["text_soft"]}">::</text>'
            f'<text x="172" y="{ry}" font-family="{f["sans"]}" font-size="13.5" font-weight="600" fill="{c["text"]}">{esc(val)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 318" width="680" height="318" role="img" aria-label="Developer identity telemetry card">
  <title>Developer Identity Card — {esc(profile["display_name"])}</title>
  <desc>{esc(profile["role"])} based in {esc(profile["location"])}</desc>
  <defs>
    <linearGradient id="idBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["surface"]}"/>
      <stop offset="100%" stop-color="#0b0f24"/>
    </linearGradient>
    <linearGradient id="idBorder" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.8"/>
    </linearGradient>
    <linearGradient id="waveGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}"/>
      <stop offset="50%" stop-color="{c["blue"]}"/>
      <stop offset="100%" stop-color="{c["violet"]}"/>
    </linearGradient>
  </defs>
  <style>
    .wave {{
      stroke-dasharray: 720;
      stroke-dashoffset: 720;
      animation: drawWave 4.8s ease-in-out infinite;
    }}
    .ping {{
      animation: pingRing 2.6s ease-out infinite;
      transform-origin: 626px 32px;
    }}
    @keyframes drawWave {{
      0% {{ stroke-dashoffset: 720; opacity: 0.4; }}
      50% {{ stroke-dashoffset: 0; opacity: 1; }}
      100% {{ stroke-dashoffset: -720; opacity: 0.4; }}
    }}
    @keyframes pingRing {{
      0% {{ transform: scale(0.7); opacity: 0.9; }}
      100% {{ transform: scale(2.2); opacity: 0; }}
    }}
    {reduced_motion_css(".wave { stroke-dashoffset: 0 !important; opacity: 0.9 !important; } .ping { display: none; }")}
  </style>

  <rect x="1.5" y="1.5" width="677" height="315" rx="16" fill="url(#idBg)" stroke="url(#idBorder)" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="1.5" y="1.5" width="677" height="52" rx="16" fill="#080e1f"/>
  <rect x="1.5" y="34" width="677" height="20" fill="#080e1f"/>
  <line x1="2" y1="54" x2="678" y2="54" stroke="{c["border"]}" stroke-width="1"/>
  <text x="34" y="33" font-family="{f["mono"]}" font-size="12.5" font-weight="700" fill="{c["cyan"]}" letter-spacing="2">DEVELOPER_IDENTITY.SYS</text>
  <text x="580" y="33" text-anchor="end" font-family="{f["mono"]}" font-size="10.5" fill="{c["mint"]}" letter-spacing="1.6">VERIFIED</text>
  <circle cx="626" cy="32" r="5" fill="{c["mint"]}"/>
  <circle cx="626" cy="32" r="5" fill="none" stroke="{c["mint"]}" stroke-width="1.5" class="ping"/>

  <!-- Key/value telemetry rows -->
  {"".join(row_els)}

  <!-- Focus pills -->
  <text x="34" y="210" font-family="{f["mono"]}" font-size="10" fill="{c["muted"]}" letter-spacing="1.8">PRIMARY FOCUS MODULES</text>
  {"".join(chips)}

  <!-- Bottom oscilloscope waveform -->
  <line x1="34" y1="268" x2="646" y2="268" stroke="{c["border"]}" stroke-width="1" stroke-dasharray="4 6"/>
  <path d="M 34 286 L 120 286 L 140 272 L 154 298 L 168 276 L 182 286 L 280 286 L 296 270 L 312 300 L 326 274 L 340 286 L 455 286 L 474 276 L 488 296 L 502 272 L 516 286 L 646 286"
        fill="none" stroke="url(#waveGrad)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity="0.28"/>
  <path d="M 34 286 L 120 286 L 140 272 L 154 298 L 168 276 L 182 286 L 280 286 L 296 270 L 312 300 L 326 274 L 340 286 L 455 286 L 474 276 L 488 296 L 502 272 L 516 286 L 646 286"
        fill="none" stroke="url(#waveGrad)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" class="wave"/>

  {hud_corners(14, 14, 652, 290, size=11, stroke=c["cyan"], stroke_width=1.4, opacity=0.65)}
</svg>'''


def build_framed_avatar(image_path: Path) -> str:
    """Wrap the custom illustrated portrait JPEG in an animated holographic HUD SVG frame."""
    profile = load_profile()
    theme = load_theme()
    c = theme["colors"]
    f = theme["fonts"]
    handle = profile["handle"].upper()
    b64 = base64.b64encode(image_path.read_bytes()).decode("ascii")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 420 420" width="420" height="420" role="img" aria-labelledby="fav-title fav-desc">
  <title id="fav-title">{esc(profile["display_name"])} — Illustrated Cyberpunk Avatar</title>
  <desc id="fav-desc">Custom illustrated cyberpunk developer portrait inside an animated holographic HUD portal.</desc>
  <defs>
    <linearGradient id="frGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["cyan"]}"/>
      <stop offset="50%" stop-color="{c["blue"]}"/>
      <stop offset="100%" stop-color="{c["violet"]}"/>
    </linearGradient>
    <radialGradient id="frBack" cx="50%" cy="46%" r="54%">
      <stop offset="0%" stop-color="#11224a" stop-opacity="0.8"/>
      <stop offset="65%" stop-color="#070d1f" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{c["bg_void"]}"/>
    </radialGradient>
    <linearGradient id="frScan" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{c["cyan"]}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{c["cyan"]}" stop-opacity="0"/>
    </linearGradient>
    <filter id="frGlow" x="-25%" y="-25%" width="150%" height="150%">
      <feGaussianBlur stdDeviation="3.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="frCircle">
      <circle cx="210" cy="200" r="144"/>
    </clipPath>
  </defs>
  <style>
    .rot-cw {{ transform-origin: 210px 200px; animation: cw 26s linear infinite; }}
    .rot-ccw {{ transform-origin: 210px 200px; animation: ccw 17s linear infinite; }}
    .pulse-led {{ animation: led 1.9s ease-in-out infinite; }}
    .scan-bar {{ animation: scan 5.4s linear infinite; }}
    @keyframes cw {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes ccw {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
    @keyframes led {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
    @keyframes scan {{
      0% {{ transform: translateY(-165px); opacity: 0; }}
      15% {{ opacity: 0.85; }}
      85% {{ opacity: 0.7; }}
      100% {{ transform: translateY(165px); opacity: 0; }}
    }}
    {reduced_motion_css(".scan-bar { display: none; }")}
  </style>

  <!-- Outer dark cyber card -->
  <rect x="4" y="4" width="412" height="412" rx="22" fill="url(#frBack)" stroke="url(#frGrad)" stroke-width="1.6" stroke-opacity="0.65"/>

  <!-- Rotating HUD reticle rings -->
  <g class="rot-cw">
    <circle cx="210" cy="200" r="176" fill="none" stroke="{c["cyan"]}" stroke-opacity="0.34" stroke-width="1.4" stroke-dasharray="22 14 4 14"/>
    <circle cx="210" cy="24" r="4" fill="{c["cyan"]}" filter="url(#frGlow)"/>
    <circle cx="386" cy="200" r="3.6" fill="{c["violet"]}" filter="url(#frGlow)"/>
    <circle cx="210" cy="376" r="3.6" fill="{c["blue"]}"/>
  </g>
  <g class="rot-ccw">
    <circle cx="210" cy="200" r="158" fill="none" stroke="{c["violet"]}" stroke-opacity="0.52" stroke-width="1.8" stroke-dasharray="50 22 10 18"/>
    <circle cx="52" cy="200" r="3.6" fill="{c["mint"]}" filter="url(#frGlow)"/>
  </g>

  <!-- Custom illustrated portrait clipped inside portal -->
  <circle cx="210" cy="200" r="147" fill="none" stroke="url(#frGrad)" stroke-width="3" filter="url(#frGlow)"/>
  <g clip-path="url(#frCircle)">
    <image x="62" y="52" width="296" height="296" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{b64}" xlink:href="data:image/jpeg;base64,{b64}"/>
    <rect x="62" y="182" width="296" height="32" fill="url(#frScan)" class="scan-bar"/>
  </g>

  <!-- Corner brackets & telemetry pill -->
  {hud_corners(18, 18, 384, 384, size=14, stroke=c["cyan"], stroke_width=1.8, opacity=0.78)}
  <g transform="translate(102, 362)">
    <rect x="0" y="0" width="216" height="32" rx="16" fill="{c["surface"]}" fill-opacity="0.96" stroke="url(#frGrad)" stroke-width="1.5"/>
    <circle cx="20" cy="16" r="4" fill="{c["mint"]}" class="pulse-led" filter="url(#frGlow)"/>
    <text x="115" y="20" text-anchor="middle" font-family="{f["mono"]}" font-size="11.2" font-weight="700" fill="{c["text"]}" letter-spacing="1.5">{esc(handle)}</text>
  </g>
</svg>'''


def main() -> None:
    write_svg("developer-avatar.svg", build_developer_avatar())
    write_svg("identity-card.svg", build_identity_card())
    portrait_path = ASSETS_DIR / "developer-avatar.jpg"
    if portrait_path.exists():
        write_svg("developer-avatar-framed.svg", build_framed_avatar(portrait_path))
        print("Generated developer-avatar.svg, developer-avatar-framed.svg, and identity-card.svg")
    else:
        print("Generated developer-avatar.svg and identity-card.svg")


if __name__ == "__main__":
    main()
