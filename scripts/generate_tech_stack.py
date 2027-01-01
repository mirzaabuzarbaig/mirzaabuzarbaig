"""Generate animated tech-stack.svg from config/tech-stack.json."""

from __future__ import annotations

from common import (
    color_of,
    esc,
    estimate_text_width,
    hud_corners,
    load_tech_stack,
    load_theme,
    reduced_motion_css,
    write_svg,
)


def build_tech_stack() -> str:
    data = load_tech_stack()
    theme = load_theme()
    c = theme["colors"]
    f = theme["fonts"]
    cats = data["categories"]

    # 2 columns x 3 rows grid layout (last row spans full width cleanly)
    card_w = 512
    card_h = 122
    gap_x = 24
    gap_y = 16
    start_x = 26
    start_y = 66

    blocks = []
    for idx, cat in enumerate(cats):
        accent = color_of(theme, cat["accent"])
        if idx < 4:
            col = idx % 2
            row = idx // 2
            x = start_x + col * (card_w + gap_x)
            y = start_y + row * (card_h + gap_y)
            w = card_w
            this_h = card_h
        else:
            # 5th module spans full width cleanly with single balanced row height
            x = start_x
            y = start_y + 2 * (card_h + gap_y)
            w = card_w * 2 + gap_x
            this_h = 92

        pills = []
        px = 20
        py = 50
        for item in cat["items"]:
            pw = max(60, int(estimate_text_width(item, 11.2, mono=True) + 24))
            if px + pw > w - 18:
                px = 20
                py += 34
            pills.append(
                f'<g transform="translate({px}, {py})">'
                f'<rect width="{pw}" height="28" rx="6" fill="#081022" stroke="{accent}" stroke-opacity="0.55" stroke-width="1.2"/>'
                f'<circle cx="11" cy="14" r="2.6" fill="{accent}"/>'
                f'<text x="20" y="18" font-family="{f["mono"]}" font-size="11.2" font-weight="600" fill="{c["text"]}">{esc(item)}</text>'
                f"</g>"
            )
            px += pw + 10

        delay = f"{idx * 0.6:.1f}s"
        blocks.append(f'''
  <g transform="translate({x}, {y})">
    <rect width="{w}" height="{this_h}" rx="12" fill="{c["surface"]}" fill-opacity="0.92" stroke="{c["border_bright"]}" stroke-width="1.2"/>
    <rect x="0" y="0" width="4" height="{this_h}" rx="2" fill="{accent}"/>
    <rect x="0" y="0" width="{w}" height="34" rx="12" fill="{accent}" fill-opacity="0.06"/>
    <circle cx="24" cy="24" r="4" fill="{accent}" class="node-pulse" style="animation-delay: {delay};"/>
    <text x="36" y="28" font-family="{f["mono"]}" font-size="12" font-weight="700" fill="{accent}" letter-spacing="1.8">{esc(cat["code"])} // {esc(cat["title"])}</text>
    <line x1="20" y1="38" x2="{w - 20}" y2="38" stroke="{c["border"]}" stroke-width="1"/>
    <line x1="20" y1="38" x2="{w - 20}" y2="38" stroke="{accent}" stroke-width="1.4" class="scan-line" style="animation-delay: {delay};"/>
    {"".join(pills)}
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 462" width="1100" height="462" role="img" aria-label="Animated technology stack matrix">
  <title>Technology Stack Matrix</title>
  <desc>Verified languages, AI frameworks, frontend, backend, data, and deployment tools used across public repositories.</desc>
  <defs>
    <linearGradient id="tsBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="100%" stop-color="#0b0920"/>
    </linearGradient>
    <linearGradient id="tsBorder" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.8"/>
      <stop offset="50%" stop-color="{c["blue"]}" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.8"/>
    </linearGradient>
    <pattern id="tsGrid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="{c["grid_line"]}" stroke-width="0.6" opacity="0.6"/>
    </pattern>
  </defs>
  <style>
    .node-pulse {{
      animation: nodeGlow 2.4s ease-in-out infinite;
    }}
    .scan-line {{
      stroke-dasharray: 90 500;
      stroke-dashoffset: 590;
      animation: lineFlow 4.5s linear infinite;
    }}
    @keyframes nodeGlow {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes lineFlow {{
      to {{ stroke-dashoffset: 0; }}
    }}
    {reduced_motion_css(".scan-line { display: none; }")}
  </style>

  <rect x="2" y="2" width="1096" height="458" rx="18" fill="url(#tsBg)" stroke="url(#tsBorder)" stroke-width="1.6"/>
  <rect x="2" y="2" width="1096" height="458" rx="18" fill="url(#tsGrid)"/>

  <!-- Header -->
  <text x="28" y="39" font-family="{f["mono"]}" font-size="13.5" font-weight="700" fill="{c["cyan"]}" letter-spacing="2.2">TECH_STACK // VERIFIED ARSENAL</text>
  <text x="1072" y="39" text-anchor="end" font-family="{f["mono"]}" font-size="11" fill="{c["muted"]}" letter-spacing="1.6">SOURCED FROM PUBLIC REPOS</text>
  <line x1="28" y1="52" x2="1072" y2="52" stroke="{c["border"]}" stroke-width="1"/>

  {"".join(blocks)}

  {hud_corners(14, 14, 1072, 434, size=14, stroke=c["cyan"], stroke_width=1.6, opacity=0.65)}
</svg>'''


def main() -> None:
    write_svg("tech-stack.svg", build_tech_stack())
    print("Generated tech-stack.svg")


if __name__ == "__main__":
    main()
