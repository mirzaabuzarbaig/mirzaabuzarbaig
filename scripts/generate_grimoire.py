"""Generate cohesive Black Clover Grimoire SVG elements, manuscript telemetry ledgers,
and typographically composed hero/closing artwork inside assets/grimoire/.

Does NOT modify any existing cyberpunk files or README.md.
"""

from __future__ import annotations

import base64
import datetime as dt
import html
import json
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
GRIMOIRE_DIR = ROOT / "assets" / "grimoire"
RAW_DIR = GRIMOIRE_DIR / "raw"
SNAPSHOT_PATH = CONFIG_DIR / "telemetry-snapshot.json"

SERIF_BOLD_CANDIDATES = [
    r"C:\Windows\Fonts\palab.ttf",
    r"C:\Windows\Fonts\GARABD.TTF",
    r"C:\Windows\Fonts\georgiab.ttf",
    r"C:\Windows\Fonts\timesbd.ttf",
]
SERIF_REG_CANDIDATES = [
    r"C:\Windows\Fonts\pala.ttf",
    r"C:\Windows\Fonts\GARA.TTF",
    r"C:\Windows\Fonts\georgia.ttf",
    r"C:\Windows\Fonts\times.ttf",
]
SERIF_ITALIC_CANDIDATES = [
    r"C:\Windows\Fonts\palai.ttf",
    r"C:\Windows\Fonts\GARAIT.TTF",
    r"C:\Windows\Fonts\georgiai.ttf",
    r"C:\Windows\Fonts\timesi.ttf",
]


def load_grimoire_config() -> dict[str, Any]:
    return json.loads((CONFIG_DIR / "grimoire.json").read_text(encoding="utf-8"))


def load_snapshot() -> dict[str, Any]:
    return json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))


def esc(val: Any) -> str:
    return html.escape(str(val), quote=True)


def write_svg(name: str, svg: str) -> Path:
    GRIMOIRE_DIR.mkdir(parents=True, exist_ok=True)
    out = GRIMOIRE_DIR / name
    out.write_text(svg.strip() + "\n", encoding="utf-8")
    return out


def pick_font(candidates: list[str], size: int) -> ImageFont.FreeTypeFont:
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def reduced_motion_block() -> str:
    return (
        "@media (prefers-reduced-motion: reduce) {"
        "  *, *::before, *::after {"
        "    animation: none !important;"
        "    transition: none !important;"
        "  }"
        "}"
    )


def four_leaf_clover(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0) -> str:
    """Clean, symmetrical four-leaf clover vector ornament."""
    # Four heart-shaped leaves rotated at 0, 90, 180, 270
    leaf = (
        f"M 0 0 "
        f"C {-r * 0.55:.2f} {-r * 0.35:.2f}, {-r * 0.62:.2f} {-r * 0.98:.2f}, 0 {-r * 0.72:.2f} "
        f"C {r * 0.62:.2f} {-r * 0.98:.2f}, {r * 0.55:.2f} {-r * 0.35:.2f}, 0 0 Z"
    )
    leaves = "".join(
        f'<path d="{leaf}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" transform="rotate({deg})"/>'
        for deg in (45, 135, 225, 315)
    )
    stem = (
        f'<path d="M 0 {r * 0.25:.2f} Q {r * 0.14:.2f} {r * 0.85:.2f} {r * 0.42:.2f} {r * 1.1:.2f}" '
        f'fill="none" stroke="{fill}" stroke-width="{max(1.2, r * 0.14):.2f}" stroke-linecap="round"/>'
    )
    return f'<g transform="translate({cx:.2f}, {cy:.2f})">{leaves}{stem}</g>'


def build_clover_divider(cfg: dict[str, Any]) -> str:
    p = cfg["palette"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 34" width="960" height="34" role="presentation">
  <defs>
    <linearGradient id="divFadeL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p["gold"]}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{p["gold"]}" stop-opacity="0.58"/>
      <stop offset="100%" stop-color="{p["gold"]}" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="divFadeR" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p["gold"]}" stop-opacity="0.95"/>
      <stop offset="70%" stop-color="{p["gold"]}" stop-opacity="0.58"/>
      <stop offset="100%" stop-color="{p["gold"]}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .clover-breath {{ animation: softBreath 6s ease-in-out infinite; }}
    @keyframes softBreath {{ 0%, 100% {{ opacity: 0.94; }} 50% {{ opacity: 0.68; }} }}
    {reduced_motion_block()}
  </style>
  <line x1="40" y1="17" x2="444" y2="17" stroke="url(#divFadeL)" stroke-width="1.4"/>
  <line x1="516" y1="17" x2="920" y2="17" stroke="url(#divFadeR)" stroke-width="1.4"/>
  <circle cx="448" cy="17" r="2" fill="{p["gold"]}" opacity="0.78"/>
  <circle cx="512" cy="17" r="2" fill="{p["gold"]}" opacity="0.78"/>
  <circle cx="480" cy="17" r="13" fill="none" stroke="{p["gold_soft"]}" stroke-width="0.9" opacity="0.55"/>
  <g class="clover-breath">
    {four_leaf_clover(480, 16.5, 9.2, p["emerald_soft"], p["gold"], 0.45)}
  </g>
</svg>'''


def build_clover_seal(cfg: dict[str, Any]) -> str:
    p = cfg["palette"]
    # Subtle radial tick marks around the wax seal compass ring
    ticks = []
    for i in range(24):
        deg = i * 15
        inner = 53 if i % 6 == 0 else 56
        sw = 1.6 if i % 6 == 0 else 0.9
        ticks.append(
            f'<line x1="70" y1="{70 - inner}" x2="70" y2="{70 - 61}" stroke="{p["gold"]}" '
            f'stroke-opacity="{0.75 if i % 6 == 0 else 0.4}" stroke-width="{sw}" transform="rotate({deg} 70 70)"/>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 140" width="140" height="140" role="img" aria-label="The Clover Seal emblem">
  <title>The Clover Seal</title>
  <desc>An antique gold and forest-green four-leaf clover seal.</desc>
  <defs>
    <radialGradient id="sealBg" cx="46%" cy="40%" r="58%">
      <stop offset="0%" stop-color="#193A2B"/>
      <stop offset="70%" stop-color="{p["forest_deep"]}"/>
      <stop offset="100%" stop-color="{p["near_black"]}"/>
    </radialGradient>
    <radialGradient id="sealHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p["emerald"]}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{p["near_black"]}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .seal-ring {{ transform-origin: 70px 70px; animation: slowTurn 48s linear infinite; }}
    @keyframes slowTurn {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    {reduced_motion_block()}
  </style>
  <circle cx="70" cy="70" r="68" fill="url(#sealHalo)"/>
  <circle cx="70" cy="70" r="62" fill="url(#sealBg)" stroke="{p["gold"]}" stroke-width="1.6"/>
  <circle cx="70" cy="70" r="50" fill="none" stroke="{p["gold_soft"]}" stroke-width="1" stroke-dasharray="3 4"/>
  <g class="seal-ring">{"".join(ticks)}</g>
  <polygon points="70,28 112,70 70,112 28,70" fill="none" stroke="{p["gold_soft"]}" stroke-opacity="0.45" stroke-width="1"/>
  {four_leaf_clover(70, 68, 25, p["emerald"], p["gold"], 0.85)}
  <circle cx="70" cy="68" r="2.8" fill="{p["parchment"]}" opacity="0.88"/>
</svg>'''


def build_progression_record(cfg: dict[str, Any], snap: dict[str, Any]) -> str:
    """Restrained parchment-and-emerald manuscript combining Repo Record & Language Archive."""
    p = cfg["palette"]
    serif = "Palatino, 'Palatino Linotype', 'Book Antiqua', Georgia, serif"
    sans = "'Segoe UI', system-ui, -apple-system, sans-serif"

    # Left column: Repository Record
    rows = [
        ("Public Repositories", str(snap.get("public_repos", 0))),
        ("Recorded Commits", str(snap.get("total_commits_sampled", 0))),
        ("Stars Received", str(snap.get("stars", 0))),
        ("Repository Forks", str(snap.get("forks", 0))),
        ("Followers / Following", f'{snap.get("followers", 0)} / {snap.get("following", 0)}'),
        ("Active Since", str(snap.get("created_label", "OCT 2025")).title()),
    ]
    left_els = []
    for idx, (label, val) in enumerate(rows):
        y = 104 + idx * 32
        left_els.append(
            f'<text x="48" y="{y}" font-family="{sans}" font-size="12.5" fill="{p["sage"]}">{esc(label)}</text>'
            f'<text x="430" y="{y}" text-anchor="end" font-family="{serif}" font-size="15.5" font-weight="700" fill="{p["parchment"]}">{esc(val)}</text>'
            + (
                f'<line x1="48" y1="{y + 11}" x2="430" y2="{y + 11}" stroke="{p["line_subtle"]}" stroke-width="0.9"/>'
                if idx < len(rows) - 1
                else ""
            )
        )

    # Right column: Language archive bars (forest/emerald/gold/parchment palette — zero neon!)
    lang_palette = ["#2E9E66", "#B99A55", "#5BA882", "#8F7742", "#D3C5A3", "#607D6B"]
    langs: dict[str, int] = snap.get("languages", {})
    total = sum(langs.values()) or 1
    right_els = []
    for idx, (lang, val) in enumerate(list(langs.items())[:6]):
        pct = (val / total) * 100.0
        col = lang_palette[idx % len(lang_palette)]
        y = 104 + idx * 32
        bw = max(5.0, (pct / 100.0) * 238.0)
        right_els.append(
            f'<text x="516" y="{y}" font-family="{sans}" font-size="12.5" fill="{p["parchment_soft"]}">{esc(lang)}</text>'
            f'<rect x="626" y="{y - 9}" width="238" height="7" rx="2" fill="#0B1410"/>'
            f'<rect x="626" y="{y - 9}" width="{bw:.1f}" height="7" rx="2" fill="{col}"/>'
            f'<text x="912" y="{y}" text-anchor="end" font-family="{serif}" font-size="12.5" fill="{p["parchment"]}">{pct:.1f}%</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 338" width="960" height="338" role="img" aria-label="GitHub repository and language record">
  <title>Archive Record — {esc(cfg["username"])}</title>
  <desc>Verified GitHub repository statistics and byte-weighted language breakdown presented as a manuscript ledger.</desc>
  <defs>
    <linearGradient id="manBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#11241B"/>
      <stop offset="100%" stop-color="#0B1410"/>
    </linearGradient>
  </defs>
  <style>{reduced_motion_block()}</style>

  <!-- Double-ruled antique manuscript frame -->
  <rect x="4" y="4" width="952" height="330" rx="4" fill="url(#manBg)" stroke="{p["gold_soft"]}" stroke-width="1.2"/>
  <rect x="12" y="12" width="936" height="314" rx="2" fill="none" stroke="{p["gold_soft"]}" stroke-opacity="0.35" stroke-width="0.9"/>

  <!-- Small clover corner marks -->
  <circle cx="12" cy="12" r="2.2" fill="{p["gold"]}"/>
  <circle cx="948" cy="12" r="2.2" fill="{p["gold"]}"/>
  <circle cx="12" cy="326" r="2.2" fill="{p["gold"]}"/>
  <circle cx="948" cy="326" r="2.2" fill="{p["gold"]}"/>

  <!-- Column headers -->
  <text x="48" y="54" font-family="{serif}" font-size="14" font-weight="700" fill="{p["gold"]}" letter-spacing="2">I.  GUILD RECORD</text>
  <text x="516" y="54" font-family="{serif}" font-size="14" font-weight="700" fill="{p["gold"]}" letter-spacing="2">II.  LANGUAGES IN THE ARCHIVE</text>
  <line x1="48" y1="68" x2="430" y2="68" stroke="{p["gold_soft"]}" stroke-opacity="0.55" stroke-width="1"/>
  <line x1="516" y1="68" x2="912" y2="68" stroke="{p["gold_soft"]}" stroke-opacity="0.55" stroke-width="1"/>

  <!-- Center gutter divider -->
  <line x1="473" y1="42" x2="473" y2="274" stroke="{p["line_subtle"]}" stroke-width="1"/>
  {four_leaf_clover(473, 158, 6.2, p["gold_soft"])}

  {"".join(left_els)}
  {"".join(right_els)}

  <line x1="48" y1="286" x2="912" y2="286" stroke="{p["line_subtle"]}" stroke-width="0.8"/>
  <text x="48" y="308" font-family="{sans}" font-size="10.5" fill="{p["sage"]}" letter-spacing="0.6">Recorded from public GitHub API  ·  Last synced {esc(snap.get("updated", ""))}</text>
  <text x="912" y="308" text-anchor="end" font-family="{sans}" font-size="10.5" fill="{p["sage"]}" letter-spacing="0.6">Byte-weighted share across public repositories</text>
</svg>'''


def build_progression_chronicle(cfg: dict[str, Any], snap: dict[str, Any]) -> str:
    """Restrained 53-week emerald clover-toned contribution grid & monthly summary."""
    p = cfg["palette"]
    serif = "Palatino, 'Palatino Linotype', 'Book Antiqua', Georgia, serif"
    sans = "'Segoe UI', system-ui, -apple-system, sans-serif"

    daily: dict[str, int] = snap.get("daily_counts", {})
    weeks = 53
    rows = 7
    cell = 13
    gap = 3
    step = cell + gap
    origin_x = 58
    origin_y = 76

    end_date = dt.date.fromisoformat(max(daily.keys())) if daily else dt.date.today()
    days_since_sun = (end_date.weekday() + 1) % 7
    last_week_start = end_date - dt.timedelta(days=days_since_sun)
    start_date = last_week_start - dt.timedelta(weeks=weeks - 1)

    def cell_fill(cnt: int) -> str:
        if cnt <= 0:
            return "#0F1D17"
        if cnt == 1:
            return "#1A4732"
        if cnt <= 3:
            return "#236946"
        if cnt <= 6:
            return "#238B57"
        return "#4EAB78"

    rects = []
    month_marks: list[tuple[int, str]] = []
    seen_month = ""
    last_label_col = -99
    total_grid = 0
    for col in range(weeks):
        wk_date = start_date + dt.timedelta(days=col * 7)
        m_lbl = wk_date.strftime("%b")
        if m_lbl != seen_month:
            seen_month = m_lbl
            if col - last_label_col >= 3:
                month_marks.append((col, m_lbl))
                last_label_col = col
        for row in range(rows):
            cur = start_date + dt.timedelta(days=col * 7 + row)
            cnt = int(daily.get(cur.isoformat(), 0))
            total_grid += cnt
            x = origin_x + col * step
            y = origin_y + row * step
            stroke = p["gold_soft"] if cnt >= 7 else "#182D23"
            sw = 0.9 if cnt >= 7 else 0.5
            rects.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{cell_fill(cnt)}" stroke="{stroke}" stroke-width="{sw}"/>'
            )

    month_els = "".join(
        f'<text x="{origin_x + col * step}" y="{origin_y - 8}" font-family="{sans}" font-size="9.5" fill="{p["sage"]}">{lbl}</text>'
        for col, lbl in month_marks
        if col < weeks - 1
    )
    day_els = (
        f'<text x="48" y="{origin_y + 1 * step + 10}" text-anchor="end" font-family="{sans}" font-size="9" fill="{p["sage"]}">Mon</text>'
        f'<text x="48" y="{origin_y + 3 * step + 10}" text-anchor="end" font-family="{sans}" font-size="9" fill="{p["sage"]}">Wed</text>'
        f'<text x="48" y="{origin_y + 5 * step + 10}" text-anchor="end" font-family="{sans}" font-size="9" fill="{p["sage"]}">Fri</text>'
    )

    legend_cols = ["#0F1D17", "#1A4732", "#236946", "#238B57", "#4EAB78"]
    legend_els = "".join(
        f'<rect x="{816 + i * 16}" y="206" width="11" height="11" rx="2" fill="{lc}" stroke="#1C3428" stroke-width="0.6"/>'
        for i, lc in enumerate(legend_cols)
    )

    # Active repositories summary line
    top_repos = snap.get("repo_commits", [])[:4]
    repo_line = "  ·  ".join(f"{name} ({cnt})" for name, cnt in top_repos)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 236" width="960" height="236" role="img" aria-label="Contribution chronicle over the past 53 weeks">
  <title>Chronicle of Commits — {esc(cfg["username"])}</title>
  <desc>53-week GitHub commit activity rendered in deep forest green and emerald tones.</desc>
  <defs>
    <linearGradient id="chBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#11241B"/>
      <stop offset="100%" stop-color="#0B1410"/>
    </linearGradient>
  </defs>
  <style>{reduced_motion_block()}</style>

  <rect x="4" y="4" width="952" height="228" rx="4" fill="url(#chBg)" stroke="{p["gold_soft"]}" stroke-width="1.2"/>
  <rect x="12" y="12" width="936" height="212" rx="2" fill="none" stroke="{p["gold_soft"]}" stroke-opacity="0.35" stroke-width="0.9"/>

  <text x="48" y="46" font-family="{serif}" font-size="14" font-weight="700" fill="{p["gold"]}" letter-spacing="2">III.  CHRONICLE OF COMMITS</text>
  <text x="912" y="46" text-anchor="end" font-family="{sans}" font-size="11.5" fill="{p["parchment_soft"]}">{total_grid} public commits in window  ·  Synced {esc(snap.get("updated", ""))}</text>

  {month_els}
  {day_els}
  {"".join(rects)}

  <text x="48" y="215" font-family="{sans}" font-size="10.2" fill="{p["sage"]}">Most active: {esc(repo_line)}</text>
  <text x="808" y="215" text-anchor="end" font-family="{sans}" font-size="9.5" fill="{p["sage"]}">Less</text>
  {legend_els}
  <text x="900" y="215" font-family="{sans}" font-size="9.5" fill="{p["sage"]}">More</text>
</svg>'''


def _letterspace_draw(
    draw: ImageDraw.ImageDraw,
    xy: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    tracking: float = 0.0,
) -> float:
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        bbox = draw.textbbox((0, 0), ch, font=font)
        x += (bbox[2] - bbox[0]) + tracking
    return x


def _letterspace_width(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, tracking: float) -> float:
    w = 0.0
    for i, ch in enumerate(text):
        bbox = draw.textbbox((0, 0), ch, font=font)
        w += (bbox[2] - bbox[0])
        if i < len(text) - 1:
            w += tracking
    return w


def compose_hero(cfg: dict[str, Any]) -> None:
    """Compose crisp hero-grimoire.jpg and subtly animated hero-grimoire.svg over the painted scene."""
    raw = RAW_DIR / "hero-grimoire.jpg"
    if not raw.exists():
        print("Skipping hero compose (raw artwork missing)")
        return

    w, h = 1280, 620
    im = Image.open(raw).convert("RGBA")
    # Center-crop to 1280x620 cinematic aspect ratio
    src_w, src_h = im.size
    target_ratio = w / h
    src_ratio = src_w / src_h
    if src_ratio > target_ratio:
        new_w = int(src_h * target_ratio)
        left = (src_w - new_w) // 2
        im = im.crop((left, 0, left + new_w, src_h))
    else:
        new_h = int(src_w / target_ratio)
        top = (src_h - new_h) // 2
        im = im.crop((0, top, src_w, top + new_h))
    im = im.resize((w, h), Image.Resampling.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.06)

    # Subtle left-side dark forest scrim for effortless serif readability
    scrim = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for x in range(w):
        if x < 680:
            t = max(0.0, 1.0 - x / 680.0)
            alpha = int(195 * (t ** 1.35))
            sd.line([(x, 0), (x, h)], fill=(11, 15, 13, alpha))
    # Gentle top/bottom vignette
    for y in range(72):
        a = int(130 * (1.0 - y / 72.0) ** 1.6)
        sd.line([(0, y), (w, y)], fill=(11, 15, 13, a))
        sd.line([(0, h - 1 - y), (w, h - 1 - y)], fill=(11, 15, 13, a))
    im = Image.alpha_composite(im, scrim)

    # Fine muted-gold manuscript border inset
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    gold = (185, 154, 85, 145)
    od.rectangle([(18, 18), (w - 19, h - 19)], outline=gold, width=1)
    od.rectangle([(24, 24), (w - 25, h - 25)], outline=(185, 154, 85, 65), width=1)

    # Subtle typography rendered in Palatino Linotype
    f_eyebrow = pick_font(SERIF_REG_CANDIDATES, 15)
    f_title = pick_font(SERIF_BOLD_CANDIDATES, 52)
    f_sub = pick_font(SERIF_ITALIC_CANDIDATES, 24)
    f_role = pick_font(SERIF_REG_CANDIDATES, 15)

    tx = 72
    parchment = (232, 220, 192, 250)
    parchment_soft = (211, 197, 163, 232)
    emerald_soft = (118, 186, 146, 220)
    gold_solid = (196, 167, 99, 240)

    # Soft shadow layer for legibility
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    shd = ImageDraw.Draw(shadow)
    sh_col = (5, 9, 7, 210)
    _letterspace_draw(shd, (tx + 1, 198 + 1), "CLOVER KINGDOM ARCHIVE", f_eyebrow, sh_col, tracking=3.5)
    _letterspace_draw(shd, (tx + 2, 238 + 2), cfg["display_name"], f_title, sh_col, tracking=3.2)
    _letterspace_draw(shd, (tx + 1, 326 + 1), cfg["subtitle"], f_sub, sh_col, tracking=0.5)
    _letterspace_draw(shd, (tx + 1, 384 + 1), cfg["role_line"], f_role, sh_col, tracking=1.6)
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=3))
    im = Image.alpha_composite(im, shadow)

    # Crisp foreground typography
    _letterspace_draw(od, (tx, 198), "CLOVER KINGDOM ARCHIVE", f_eyebrow, emerald_soft, tracking=3.5)
    _letterspace_draw(od, (tx, 238), cfg["display_name"], f_title, parchment, tracking=3.2)
    # Fine gold rule under title
    od.line([(tx, 308), (tx + 146, 308)], fill=gold_solid, width=2)
    od.ellipse([(tx + 154, 305), (tx + 160, 311)], fill=gold_solid)
    od.line([(tx + 168, 308), (tx + 260, 308)], fill=(185, 154, 85, 110), width=1)
    _letterspace_draw(od, (tx, 326), cfg["subtitle"], f_sub, parchment_soft, tracking=0.5)
    _letterspace_draw(od, (tx, 384), cfg["role_line"], f_role, (152, 168, 154, 235), tracking=1.6)

    final_img = Image.alpha_composite(im, overlay).convert("RGB")
    hero_jpg = GRIMOIRE_DIR / "hero-grimoire.jpg"
    final_img.save(hero_jpg, "JPEG", quality=88, optimize=True)

    # Wrap in SVG with subtle drifting emerald dust motes (and reduced-motion fallback)
    b64 = base64.b64encode(hero_jpg.read_bytes()).decode("ascii")
    motes = [
        (760, 420, 2.2, "#5CC08C", 9.0, 0.0),
        (825, 360, 1.8, "#B99A55", 11.0, 2.0),
        (910, 470, 2.4, "#5CC08C", 10.2, 1.2),
        (985, 320, 1.6, "#E8DCC0", 12.0, 3.4),
        (1040, 440, 2.1, "#3DA370", 9.5, 0.7),
        (1110, 380, 1.7, "#B99A55", 11.5, 2.6),
        (870, 260, 1.5, "#5CC08C", 13.0, 4.1),
        (1015, 250, 1.9, "#E8DCC0", 10.8, 1.9),
    ]
    mote_els = "".join(
        f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="{mc}" opacity="0" class="mote">'
        f'<animate attributeName="cy" values="{my};{my - 68};{my - 115}" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;0.65;0" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
        f"</circle>"
        for mx, my, mr, mc, dur, beg in motes
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="hero-g-title hero-g-desc">
  <title id="hero-g-title">{esc(cfg["display_name"])} — The Developer's Grimoire</title>
  <desc id="hero-g-desc">{esc(cfg["subtitle"])}. {esc(cfg["role_line"])}.</desc>
  <style>{reduced_motion_block()} @media (prefers-reduced-motion: reduce) {{ .mote {{ display: none; }} }}</style>
  <image x="0" y="0" width="{w}" height="{h}" href="data:image/jpeg;base64,{b64}"/>
  <g>{mote_els}</g>
</svg>'''
    write_svg("hero-grimoire.svg", svg)
    print(f"Composed hero-grimoire.jpg ({hero_jpg.stat().st_size} B) and hero-grimoire.svg")


def compose_closing(cfg: dict[str, Any]) -> None:
    raw = RAW_DIR / "closing-grimoire.jpg"
    if not raw.exists():
        print("Skipping closing compose (raw artwork missing)")
        return

    w, h = 1280, 460
    im = Image.open(raw).convert("RGBA")
    src_w, src_h = im.size
    target_ratio = w / h
    src_ratio = src_w / src_h
    if src_ratio > target_ratio:
        new_w = int(src_h * target_ratio)
        left = (src_w - new_w) // 2
        im = im.crop((left, 0, left + new_w, src_h))
    else:
        new_h = int(src_w / target_ratio)
        top = int((src_h - new_h) * 0.58)
        im = im.crop((0, top, src_w, top + new_h))
    im = im.resize((w, h), Image.Resampling.LANCZOS)

    scrim = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for x in range(740):
        t = max(0.0, 1.0 - x / 740.0)
        sd.line([(x, 0), (x, h)], fill=(11, 15, 13, int(195 * (t ** 1.3))))
    im = Image.alpha_composite(im, scrim)

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rectangle([(18, 18), (w - 19, h - 19)], outline=(185, 154, 85, 130), width=1)

    f_msg = pick_font(SERIF_BOLD_CANDIDATES, 34)
    f_sub = pick_font(SERIF_ITALIC_CANDIDATES, 19)
    f_small = pick_font(SERIF_REG_CANDIDATES, 13)

    tx = 76
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    shd = ImageDraw.Draw(shadow)
    _letterspace_draw(shd, (tx + 1, 182), cfg["closing_message"], f_msg, (4, 8, 6, 210), tracking=2.6)
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=3))
    im = Image.alpha_composite(im, shadow)

    _letterspace_draw(od, (tx, 180), cfg["closing_message"], f_msg, (232, 220, 192, 248), tracking=2.6)
    od.line([(tx, 234), (tx + 130, 234)], fill=(185, 154, 85, 220), width=1)
    _letterspace_draw(od, (tx, 250), "Every commit is another page inscribed in the archive.", f_sub, (186, 196, 182, 220), tracking=0.3)
    _letterspace_draw(od, (tx, 294), "MIRZA ABUZAR BAIG  ·  GITHUB.COM/MIRZAABUZARBAIG", f_small, (185, 154, 85, 195), tracking=1.6)

    out = GRIMOIRE_DIR / "closing-grimoire.jpg"
    Image.alpha_composite(im, overlay).convert("RGB").save(out, "JPEG", quality=86, optimize=True)
    print(f"Composed closing-grimoire.jpg ({out.stat().st_size} B)")


def optimize_quest_plates(cfg: dict[str, Any]) -> None:
    """Crop & lightly frame all 3 quest thumbnails to unified 640x360 plates."""
    w, h = 640, 360
    for q in cfg["quests"]:
        raw = RAW_DIR / f"quest-{q['id']}.jpg"
        if not raw.exists():
            print(f"Skipping quest plate {q['id']} (raw missing)")
            continue
        im = Image.open(raw).convert("RGBA")
        src_w, src_h = im.size
        target_ratio = w / h
        src_ratio = src_w / src_h
        if src_ratio > target_ratio:
            new_w = int(src_h * target_ratio)
            left = (src_w - new_w) // 2
            im = im.crop((left, 0, left + new_w, src_h))
        else:
            new_h = int(src_w / target_ratio)
            top = (src_h - new_h) // 2
            im = im.crop((0, top, src_w, top + new_h))
        im = im.resize((w, h), Image.Resampling.LANCZOS)

        # Hairline antique gold manuscript border inside the plate
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        fd = ImageDraw.Draw(frame)
        fd.rectangle([(0, 0), (w - 1, h - 1)], outline=(185, 154, 85, 165), width=2)
        fd.rectangle([(6, 6), (w - 7, h - 7)], outline=(185, 154, 85, 70), width=1)
        out = GRIMOIRE_DIR / f"quest-{q['id']}.jpg"
        Image.alpha_composite(im, frame).convert("RGB").save(out, "JPEG", quality=85, optimize=True)
        print(f"Optimized {out.name} ({out.stat().st_size} B)")


def main() -> None:
    cfg = load_grimoire_config()
    snap = load_snapshot()
    write_svg("clover-divider.svg", build_clover_divider(cfg))
    write_svg("clover-seal.svg", build_clover_seal(cfg))
    write_svg("progression-record.svg", build_progression_record(cfg, snap))
    write_svg("progression-chronicle.svg", build_progression_chronicle(cfg, snap))
    compose_hero(cfg)
    compose_closing(cfg)
    optimize_quest_plates(cfg)
    print("Grimoire asset build complete.")


if __name__ == "__main__":
    main()
