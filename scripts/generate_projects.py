"""Generate animated project showcase SVG cards from config/projects.json."""

from __future__ import annotations

from typing import Any

from common import (
    color_of,
    esc,
    estimate_text_width,
    hud_corners,
    load_projects,
    load_theme,
    reduced_motion_css,
    wrap_text,
    write_svg,
)


def _mini_visual(kind: str, x: float, y: float, w: float, h: float, c1: str, c2: str, c: dict[str, str], f: dict[str, str]) -> str:
    """Custom animated vector diagram per featured project."""
    if kind == "route":
        # VOYA AI: animated flight/travel cost-optimization route radar
        return f'''
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{h}" rx="12" fill="#070d1f" stroke="{c1}" stroke-opacity="0.32" stroke-width="1"/>
      <line x1="20" y1="{h * 0.55:.0f}" x2="{w - 20}" y2="{h * 0.55:.0f}" stroke="{c["grid_line"]}" stroke-width="1" stroke-dasharray="4 6"/>
      <line x1="{w * 0.5:.0f}" y1="18" x2="{w * 0.5:.0f}" y2="{h - 18}" stroke="{c["grid_line"]}" stroke-width="1" stroke-dasharray="4 6"/>
      <!-- Curved flight routes -->
      <path id="routePathA" d="M 36 {h - 46} Q {w * 0.42:.0f} 18 {w - 40} 54" fill="none" stroke="{c1}" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="5 5"/>
      <path d="M 36 {h - 46} Q {w * 0.42:.0f} 18 {w - 40} 54" fill="none" stroke="{c1}" stroke-width="2.2" class="route-pulse"/>
      <path d="M 36 {h - 46} Q {w * 0.55:.0f} {h - 14} {w - 40} 54" fill="none" stroke="{c2}" stroke-opacity="0.4" stroke-width="1.6"/>
      <!-- Waypoint nodes -->
      <circle cx="36" cy="{h - 46}" r="6" fill="{c1}"/>
      <circle cx="36" cy="{h - 46}" r="11" fill="none" stroke="{c1}" stroke-opacity="0.5" class="ring-ping"/>
      <circle cx="{w * 0.46:.0f}" cy="58" r="5" fill="{c["mint"]}"/>
      <circle cx="{w - 40}" cy="54" r="6" fill="{c["violet"]}"/>
      <!-- Moving traveler pulse -->
      <circle r="4.5" fill="#ffffff" class="mover">
        <animateMotion dur="4.2s" repeatCount="indefinite" path="M 36 {h - 46} Q {w * 0.42:.0f} 18 {w - 40} 54"/>
      </circle>
      <text x="16" y="24" font-family="{f["mono"]}" font-size="9.5" fill="{c1}" letter-spacing="1.4">ROUTE_OPT :: ACTIVE</text>
      <text x="16" y="{h - 14}" font-family="{f["mono"]}" font-size="9" fill="{c["muted"]}">ORIGIN</text>
      <text x="{w - 16}" y="{h - 14}" text-anchor="end" font-family="{f["mono"]}" font-size="9" fill="{c["muted"]}">DEST // OPTIMAL</text>
    </g>'''

    if kind == "graph":
        # Agentic RAG: QUERY -> RETRIEVE -> PLAN -> ACT flow
        nodes = [
            (22, "QUERY", c1),
            (136, "RAG", c2),
            (250, "AGENT", c["blue"]),
            (364, "ACT", c["mint"]),
        ]
        node_els = []
        for idx, (nx, lbl, col) in enumerate(nodes):
            delay = f"{idx * 0.7:.1f}s"
            node_els.append(
                f'<g transform="translate({nx}, 12)">'
                f'<rect width="84" height="32" rx="7" fill="#091329" stroke="{col}" stroke-width="1.3"/>'
                f'<circle cx="14" cy="16" r="3" fill="{col}" class="step-dot" style="animation-delay:{delay};"/>'
                f'<text x="48" y="20" text-anchor="middle" font-family="{f["mono"]}" font-size="9.5" font-weight="700" fill="{c["text"]}">{lbl}</text>'
                f"</g>"
            )
            if idx < len(nodes) - 1:
                node_els.append(
                    f'<line x1="{nx + 84}" y1="28" x2="{nx + 114}" y2="28" stroke="{c1}" stroke-width="1.6" stroke-dasharray="4 3" class="flow-dash"/>'
                )
        return f'''
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{h}" rx="10" fill="#070d1f" stroke="{c1}" stroke-opacity="0.28" stroke-width="1"/>
      {"".join(node_els)}
    </g>'''

    # FoodForAll: hub & spoke distribution network
    hub_x = w * 0.5
    hub_y = h * 0.5
    spokes = [
        (56, 18), (w - 56, 18), (112, h - 14), (w - 112, h - 14),
        (188, 16), (w - 188, 16),
    ]
    lines = []
    dots = []
    for idx, (sx, sy) in enumerate(spokes):
        col = c1 if idx % 2 == 0 else c2
        lines.append(
            f'<line x1="{hub_x:.0f}" y1="{hub_y:.0f}" x2="{sx:.0f}" y2="{sy:.0f}" stroke="{col}" stroke-opacity="0.45" stroke-width="1.4" stroke-dasharray="4 4" class="flow-dash"/>'
        )
        dots.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="4.5" fill="{col}"/>')
    return f'''
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{h}" rx="10" fill="#070d1f" stroke="{c1}" stroke-opacity="0.28" stroke-width="1"/>
      {"".join(lines)}
      {"".join(dots)}
      <circle cx="{hub_x:.0f}" cy="{hub_y:.0f}" r="11" fill="{c["surface_alt"]}" stroke="{c["mint"]}" stroke-width="1.8"/>
      <circle cx="{hub_x:.0f}" cy="{hub_y:.0f}" r="4" fill="{c["mint"]}" class="step-dot"/>
      <text x="14" y="32" font-family="{f["mono"]}" font-size="9" fill="{c["muted"]}">DISTRIBUTION</text>
      <text x="{w - 14}" y="32" text-anchor="end" font-family="{f["mono"]}" font-size="9" fill="{c["mint"]}">ML ACTIVE</text>
    </g>'''


def build_project_card(proj: dict[str, Any], theme: dict[str, Any]) -> str:
    c = theme["colors"]
    f = theme["fonts"]
    c1 = color_of(theme, proj["accent"])
    c2 = color_of(theme, proj.get("secondary_accent", "violet"))
    is_wide = proj.get("layout") == "wide"

    w = 1100 if is_wide else 532
    h = 248 if is_wide else 292
    text_max_w = 668 if is_wide else 476
    desc_chars = 82 if is_wide else 58
    desc_lines = wrap_text(proj["description"], desc_chars)[:3]

    # Tech pills
    pills = []
    px = 32
    py = 186 if is_wide else 156
    for tag in proj["tech"]:
        pw = max(50, int(estimate_text_width(tag, 10.2, mono=True) + 16))
        if px + pw > (32 + text_max_w):
            px = 32
            py += 29
        pills.append(
            f'<g transform="translate({px}, {py})">'
            f'<rect width="{pw}" height="23" rx="5" fill="#081022" stroke="{c1}" stroke-opacity="0.5" stroke-width="1"/>'
            f'<text x="{pw / 2:.1f}" y="15.5" text-anchor="middle" font-family="{f["mono"]}" font-size="10.2" font-weight="600" fill="{c["text"]}">{esc(tag)}</text>'
            f"</g>"
        )
        px += pw + 7

    # Mini animated visual
    if is_wide:
        visual = _mini_visual(proj["visual"], 716, 46, 352, 166, c1, c2, c, f)
    else:
        visual = _mini_visual(proj["visual"], 30, 214, 472, 56, c1, c2, c, f)

    has_live = bool(proj.get("live_url"))
    badge_text = "LIVE + REPO" if has_live else "OPEN SOURCE"
    badge_col = c["mint"] if has_live else c1
    badge_x = w - 142

    desc_svg = "".join(
        f'<text x="32" y="{(118 if is_wide else 108) + i * 20}" font-family="{f["sans"]}" font-size="13" fill="{c["text_soft"]}">{esc(line)}</text>'
        for i, line in enumerate(desc_lines)
    )

    grad_id = f'pg-{proj["id"]}'
    bgrad_id = f'pb-{proj["id"]}'
    title_size = 27 if is_wide else 21

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(proj["title"])} project card">
  <title>{esc(proj["title"])} — {esc(proj["subtitle"])}</title>
  <desc>{esc(proj["description"])}</desc>
  <defs>
    <linearGradient id="{grad_id}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["surface"]}"/>
      <stop offset="100%" stop-color="#090d20"/>
    </linearGradient>
    <linearGradient id="{bgrad_id}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c1}" stop-opacity="0.85"/>
      <stop offset="55%" stop-color="{c["border_bright"]}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{c2}" stop-opacity="0.85"/>
    </linearGradient>
    <radialGradient id="glow-{proj["id"]}" cx="15%" cy="15%" r="55%">
      <stop offset="0%" stop-color="{c1}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{c1}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .route-pulse {{ stroke-dasharray: 42 220; stroke-dashoffset: 262; animation: dashMove 3.8s linear infinite; }}
    .flow-dash {{ stroke-dashoffset: 28; animation: dashFlow 2.2s linear infinite; }}
    .step-dot {{ animation: dotBlink 2.8s ease-in-out infinite; }}
    .ring-ping {{ animation: ping 2.4s ease-out infinite; transform-origin: 36px 120px; }}
    @keyframes dashMove {{ to {{ stroke-dashoffset: 0; }} }}
    @keyframes dashFlow {{ to {{ stroke-dashoffset: 0; }} }}
    @keyframes dotBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    @keyframes ping {{ 0% {{ opacity: 0.85; r: 6; }} 100% {{ opacity: 0; r: 17; }} }}
    {reduced_motion_css(".route-pulse, .mover, .ring-ping { display: none; }")}
  </style>

  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="16" fill="url(#{grad_id})" stroke="url(#{bgrad_id})" stroke-width="1.6"/>
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="16" fill="url(#glow-{proj["id"]})"/>
  <rect x="2" y="2" width="6" height="{h - 4}" rx="3" fill="{c1}"/>

  <!-- Top system bar -->
  <text x="32" y="34" font-family="{f["mono"]}" font-size="11" font-weight="700" fill="{c1}" letter-spacing="1.8">{esc(proj["code"])}</text>
  <g transform="translate({badge_x}, 16)">
    <rect width="114" height="24" rx="12" fill="#071324" stroke="{badge_col}" stroke-opacity="0.7" stroke-width="1"/>
    <circle cx="13" cy="12" r="3" fill="{badge_col}" class="step-dot"/>
    <text x="64" y="16" text-anchor="middle" font-family="{f["mono"]}" font-size="9.5" font-weight="700" fill="{badge_col}" letter-spacing="1">{badge_text}</text>
  </g>

  <!-- Title & subtitle -->
  <text x="32" y="{70 if is_wide else 65}" font-family="{f["sans"]}" font-size="{title_size}" font-weight="800" fill="{c["text"]}" letter-spacing="0.4">{esc(proj["title"])}</text>
  <text x="32" y="{94 if is_wide else 86}" font-family="{f["mono"]}" font-size="11.2" fill="{c2}" font-weight="600">{esc(proj["subtitle"])}</text>

  <!-- Description -->
  {desc_svg}

  <!-- Tech pills -->
  {"".join(pills)}

  <!-- Mini animated architecture visual -->
  {visual}

  <!-- Bottom CTA hint -->
  <text x="{w - 28}" y="{h - 14}" text-anchor="end" font-family="{f["mono"]}" font-size="10" fill="{c["muted"]}" letter-spacing="1.2">CLICK TO EXPLORE REPO -&gt;</text>

  {hud_corners(14, 14, w - 28, h - 28, size=10, stroke=c1, stroke_width=1.3, opacity=0.5)}
</svg>'''


def main() -> None:
    data = load_projects()
    theme = load_theme()
    for proj in data["featured"]:
        filename = proj["asset"].split("/")[-1]
        write_svg(filename, build_project_card(proj, theme))
    print(f"Generated {len(data['featured'])} featured project cards.")


if __name__ == "__main__":
    main()
