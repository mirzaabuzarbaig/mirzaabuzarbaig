"""Generate cinematic, GitHub-compatible looping Black Clover Grimoire GIFs
inside assets/grimoire/animations/ without modifying any existing scripts or assets.

Outputs:
  - assets/grimoire/animations/grimoire-hero.gif     (animated opening Grimoire + five-leaf clover + title)
  - assets/grimoire/animations/mana-divider.gif      (subtle anti-magic & emerald sweeping divider)
  - assets/grimoire/animations/clover-seal.gif       (rotating five-leaf clover seal medallion)
  - assets/grimoire/animations/closing-grimoire.gif  (flickering candlelight & rising emerald motes)
"""

from __future__ import annotations

import math
import random
from pathlib import Path
from typing import Iterable

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "grimoire" / "animations"
RAW_DIR = ROOT / "assets" / "grimoire" / "raw"
HERO_FIVE_LEAF = ROOT / "grimoire-portfolio" / "src" / "assets" / "hero-grimoire.jpg"
HERO_OPENING = RAW_DIR / "hero-grimoire.jpg"
CLOSING_RAW = RAW_DIR / "closing-grimoire.jpg"

FONT_BOLD = r"C:\Windows\Fonts\palab.ttf"
FONT_REG = r"C:\Windows\Fonts\pala.ttf"
FONT_ITALIC = r"C:\Windows\Fonts\palai.ttf"

# Palette — strictly restrained Clover Kingdom dark fantasy
BG_VOID = (8, 12, 10)
FOREST_DEEP = (16, 37, 28)
EMERALD = (35, 139, 87)
EMERALD_BRIGHT = (78, 198, 136)
PARCHMENT = (232, 220, 192)
GOLD = (196, 165, 90)
GOLD_DIM = (140, 117, 62)
SAGE = (152, 168, 156)


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    if Path(path).exists():
        return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def cover_crop(im: Image.Image, tw: int, th: int, x_bias: float = 0.5, y_bias: float = 0.5) -> Image.Image:
    im = im.convert("RGBA")
    sw, sh = im.size
    tr = tw / th
    sr = sw / sh
    if sr > tr:
        nw = int(sh * tr)
        left = int((sw - nw) * x_bias)
        im = im.crop((left, 0, left + nw, sh))
    else:
        nh = int(sw / tr)
        top = int((sh - nh) * y_bias)
        im = im.crop((0, top, sw, top + nh))
    return im.resize((tw, th), Image.Resampling.LANCZOS)


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def draw_tracked(
    draw: ImageDraw.ImageDraw,
    x: float,
    y: float,
    text: str,
    fnt: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    tracking: float = 2.0,
) -> float:
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=fnt, fill=fill)
        bb = draw.textbbox((0, 0), ch, font=fnt)
        cx += (bb[2] - bb[0]) + tracking
    return cx


def tracked_width(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont, tracking: float) -> float:
    total = 0.0
    for i, ch in enumerate(text):
        bb = draw.textbbox((0, 0), ch, font=fnt)
        total += bb[2] - bb[0]
        if i < len(text) - 1:
            total += tracking
    return total


def _cubic_bezier(p0: tuple[float, float], p1: tuple[float, float], p2: tuple[float, float], p3: tuple[float, float], steps: int = 12) -> list[tuple[float, float]]:
    pts: list[tuple[float, float]] = []
    for k in range(steps + 1):
        t = k / steps
        mt = 1.0 - t
        x = mt**3 * p0[0] + 3 * mt**2 * t * p1[0] + 3 * mt * t**2 * p2[0] + t**3 * p3[0]
        y = mt**3 * p0[1] + 3 * mt**2 * t * p1[1] + 3 * mt * t**2 * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def draw_five_leaf_clover(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    radius: float,
    fill: tuple[int, int, int, int],
    stroke: tuple[int, int, int, int],
    angle_deg: float = 0.0,
    sw: int = 1,
) -> None:
    """Draw an original symmetrical heart-lobed five-leaf clover emblem."""
    r = radius
    # True heart-shaped clover leaf using two cubic Bezier lobes (identical silhouette to FiveLeafClover.tsx)
    left_lobe = _cubic_bezier((0, 0), (-r * 0.62, -r * 0.28), (-r * 0.68, -r * 1.12), (0, -r * 0.78), steps=10)
    right_lobe = _cubic_bezier((0, -r * 0.78), (r * 0.68, -r * 1.12), (r * 0.62, -r * 0.28), (0, 0), steps=10)
    local_leaf = left_lobe + right_lobe[1:]

    for i in range(5):
        a = math.radians(angle_deg + i * 72.0)
        ca, sa = math.cos(a), math.sin(a)
        pts = [(cx + lx * ca - ly * sa, cy + lx * sa + ly * ca) for lx, ly in local_leaf]
        draw.polygon(pts, fill=fill)
        draw.line(pts + [pts[0]], fill=stroke, width=max(1, sw))

    # Subtle curling stem on larger emblems
    if radius >= 14:
        stem = _cubic_bezier((0, r * 0.14), (r * 0.12, r * 0.65), (r * 0.28, r * 0.92), (r * 0.42, r * 1.12), steps=10)
        spts = [(cx + sx, cy + sy) for sx, sy in stem]
        draw.line(spts, fill=stroke, width=max(1, int(radius * 0.09)))

    r_dot = max(1.4, radius * 0.11)
    draw.ellipse([(cx - r_dot, cy - r_dot), (cx + r_dot, cy + r_dot)], fill=(232, 220, 192, fill[3]))


def make_radial_glow(w: int, h: int, cx: float, cy: float, rx: float, ry: float, color: tuple[int, int, int], alpha: float) -> Image.Image:
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dist2 = ((xx - cx) / max(1.0, rx)) ** 2 + ((yy - cy) / max(1.0, ry)) ** 2
    falloff = np.exp(-dist2 * 2.15) * alpha
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., 0] = color[0]
    arr[..., 1] = color[1]
    arr[..., 2] = color[2]
    arr[..., 3] = np.clip(falloff * 255.0, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGBA")


def save_optimized_gif(
    frames: Iterable[Image.Image],
    path: Path,
    duration_ms: int,
    colors: int = 96,
    use_dither: bool = False,
) -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Single global adaptive palette across keyframes prevents palette flicker and maximizes LZW delta compression
    flist = [f.convert("RGB") for f in frames]
    sample_indices = sorted(set(np.linspace(0, len(flist) - 1, min(6, len(flist)), dtype=int).tolist()))
    sw, sh = flist[0].size
    strip = Image.new("RGB", (sw, sh * len(sample_indices)))
    for row, idx in enumerate(sample_indices):
        strip.paste(flist[idx], (0, row * sh))
    pal_img = strip.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    dither_mode = Image.Dither.FLOYDSTEINBERG if use_dither else Image.Dither.NONE
    qframes = [fr.quantize(palette=pal_img, dither=dither_mode) for fr in flist]
    qframes[0].save(
        path,
        save_all=True,
        append_images=qframes[1:],
        duration=duration_ms,
        loop=0,
        optimize=True,
        disposal=1,
    )
    return path.stat().st_size


def build_hero_gif() -> None:
    w, h = 760, 362
    n_frames = 30
    duration_ms = 120  # 3.6s smooth loop

    closed_base = cover_crop(Image.open(HERO_FIVE_LEAF), w, h, x_bias=0.58, y_bias=0.45)
    open_base = cover_crop(Image.open(HERO_OPENING), w, h, x_bias=0.56, y_bias=0.46)
    closed_base = ImageEnhance.Contrast(closed_base).enhance(1.06)
    open_base = ImageEnhance.Contrast(open_base).enhance(1.05)

    # Smooth dark-forest left scrim for crisp serif typography
    scrim_arr = np.zeros((h, w, 4), dtype=np.uint8)
    xs = np.arange(w, dtype=np.float32)
    left_a = np.clip((1.0 - xs / (w * 0.62)), 0.0, 1.0) ** 1.35 * 228.0
    scrim_arr[..., 0] = 6
    scrim_arr[..., 1] = 10
    scrim_arr[..., 2] = 8
    scrim_arr[..., 3] = left_a[None, :].astype(np.uint8)
    left_scrim = Image.fromarray(scrim_arr, mode="RGBA")

    # Subtle top & bottom fade vignette
    vig = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    for y in range(42):
        a = int(125 * (1.0 - y / 42.0) ** 1.5)
        vd.line([(0, y), (w, y)], fill=(6, 10, 8, a))
        vd.line([(0, h - 1 - y), (w, h - 1 - y)], fill=(6, 10, 8, a))

    # Deterministic swirling emerald & gold dust particles (periodic so loop is seamless!)
    rng = random.Random(42)
    particles = []
    for _ in range(38):
        particles.append({
            "x0": rng.uniform(w * 0.06, w * 0.96),
            "y0": rng.uniform(h * 0.10, h * 0.92),
            "amp_x": rng.uniform(6.0, 22.0),
            "rise": rng.uniform(45.0, 120.0),
            "r": rng.uniform(1.1, 2.7),
            "phase": rng.uniform(0.0, math.tau),
            "col": rng.choice([EMERALD_BRIGHT, EMERALD, GOLD, PARCHMENT]),
            "speed_mul": rng.choice([1, 2]),
        })

    f_eye = font(FONT_REG, 11)
    f_title = font(FONT_BOLD, 33)
    f_sub = font(FONT_REG, 10)
    f_quote = font(FONT_ITALIC, 14)

    # Focus point near the floating Grimoire on the right third
    book_cx, book_cy = w * 0.72, h * 0.49

    frames: list[Image.Image] = []
    for i in range(n_frames):
        p = i / n_frames  # 0..1 periodic phase
        theta = p * math.tau

        # Smooth cross-fade cycle:
        #   0.00 -> 0.22: Closed five-leaf clover Grimoire awakening
        #   0.22 -> 0.40: Mana bloom opens Grimoire to fanning pages
        #   0.40 -> 0.78: Open Grimoire glowing with emerald energy & clear title
        #   0.78 -> 1.00: Graceful return to floating five-leaf Grimoire
        if p < 0.20:
            open_mix = 0.0
        elif p < 0.36:
            open_mix = ease_in_out((p - 0.20) / 0.16)
        elif p < 0.80:
            open_mix = 1.0
        else:
            open_mix = 1.0 - ease_in_out((p - 0.80) / 0.20)

        # Keep background pixel-stable across holds so delta GIF compression slashes file size dramatically!
        base = Image.blend(closed_base, open_base, open_mix)

        frame = Image.alpha_composite(base, left_scrim)
        frame = Image.alpha_composite(frame, vig)

        # Emerald mana surge & subtle anti-magic black-green pulse during opening
        surge = math.exp(-((p - 0.30) / 0.12) ** 2) + 0.55 * math.exp(-((p - 0.86) / 0.10) ** 2)
        glow_alpha = 0.20 + 0.14 * (0.5 + 0.5 * math.sin(theta)) + 0.32 * surge
        emerald_glow = make_radial_glow(w, h, book_cx, book_cy, 150 + 55 * surge, 120 + 42 * surge, EMERALD_BRIGHT, min(0.62, glow_alpha))
        frame = Image.alpha_composite(frame, emerald_glow)

        # Soft anti-magic dark/emerald orbiting arc & rotating rune circle around the book
        magic = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        md = ImageDraw.Draw(magic)
        ring_r = 108 + 12 * math.sin(theta)
        ring_alpha = int(68 + 52 * surge)
        # Outer dashed gold rune ring
        for t_idx in range(28):
            ang = theta + (t_idx / 28.0) * math.tau
            r1 = ring_r - (7 if t_idx % 7 == 0 else 4)
            r2 = ring_r
            x1 = book_cx + math.cos(ang) * r1
            y1 = book_cy + math.sin(ang) * r1
            x2 = book_cx + math.cos(ang) * r2
            y2 = book_cy + math.sin(ang) * r2
            md.line([(x1, y1), (x2, y2)], fill=(*GOLD, min(210, ring_alpha + 40)), width=2 if t_idx % 7 == 0 else 1)

        # Anti-magic subtle counter-rotating dark-emerald energy arcs
        for arc_i in range(3):
            start_deg = math.degrees(-theta * 1.0) + arc_i * 120.0
            bb_r = ring_r - 18
            md.arc(
                [(book_cx - bb_r, book_cy - bb_r), (book_cx + bb_r, book_cy + bb_r)],
                start=start_deg,
                end=start_deg + 42,
                fill=(*EMERALD_BRIGHT, min(200, int(72 + 75 * surge))),
                width=2,
            )
            bb_r2 = ring_r + 12
            md.arc(
                [(book_cx - bb_r2, book_cy - bb_r2), (book_cx + bb_r2, book_cy + bb_r2)],
                start=-start_deg + 24,
                end=-start_deg + 58,
                fill=(10, 16, 14, int(130 + 60 * surge)),
                width=3,
            )

        # Subtle floating five-leaf clover sigil appearing softly above open pages
        clover_a = int((0.28 + 0.52 * open_mix) * (0.78 + 0.22 * math.sin(theta * 2.0)) * 220)
        if clover_a > 24:
            cl_y = book_cy - 102 + 5 * math.sin(theta)
            draw_five_leaf_clover(
                md,
                book_cx,
                cl_y,
                16 + 2 * surge,
                (*EMERALD, int(clover_a * 0.8)),
                (*GOLD, clover_a),
                angle_deg=math.degrees(theta) * 0.0,
                sw=1,
            )

        # Swirling periodic emerald & gold particles
        for pt in particles:
            ph = pt["phase"] + theta * pt["speed_mul"]
            px = pt["x0"] + math.sin(ph) * pt["amp_x"]
            py = (pt["y0"] - ((p * pt["speed_mul"] * pt["rise"]) % h)) % h
            twinkle = 0.5 + 0.5 * math.sin(ph * 1.5)
            pa = int((0.25 + 0.65 * twinkle) * 235)
            rr = pt["r"]
            md.ellipse([(px - rr, py - rr), (px + rr, py + rr)], fill=(*pt["col"], pa))

        frame = Image.alpha_composite(frame, magic)

        # Double-ruled antique gold frame
        ui = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ud = ImageDraw.Draw(ui)
        ud.rectangle([(12, 12), (w - 13, h - 13)], outline=(*GOLD, 138), width=1)
        ud.rectangle([(17, 17), (w - 18, h - 18)], outline=(*GOLD_DIM, 66), width=1)

        # Typography stays richly readable across the entire loop
        tx = 40
        shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        draw_tracked(sd, tx + 1, 108, "THE FIVE-LEAF GRIMOIRE", f_eye, (4, 8, 6, 220), tracking=2.2)
        draw_tracked(sd, tx + 2, 132, "MIRZA ABUZAR", f_title, (4, 8, 6, 235), tracking=2.0)
        draw_tracked(sd, tx + 2, 173, "BAIG", f_title, (4, 8, 6, 235), tracking=2.0)
        draw_tracked(sd, tx + 1, 234, "SOFTWARE DEVELOPER | CREATOR | PROBLEM SOLVER", f_sub, (4, 8, 6, 215), tracking=0.8)
        shadow = shadow.filter(ImageFilter.GaussianBlur(radius=2.2))
        frame = Image.alpha_composite(frame, shadow)

        # Small emerald five-leaf icon beside eyebrow
        draw_five_leaf_clover(ud, tx + 7, 114, 6.8, (*EMERALD_BRIGHT, 235), (*GOLD, 235), sw=1)
        draw_tracked(ud, tx + 20, 107, "THE FIVE-LEAF GRIMOIRE", f_eye, (*EMERALD_BRIGHT, 232), tracking=2.2)
        draw_tracked(ud, tx, 130, "MIRZA ABUZAR", f_title, (*PARCHMENT, 250), tracking=2.0)
        draw_tracked(ud, tx, 171, "BAIG", f_title, (*GOLD, 248), tracking=2.0)

        # Hairline antique-gold divider with glowing emerald diamond pulse
        ud.line([(tx, 219), (tx + 114, 219)], fill=(*GOLD, 230), width=2)
        d_col = (*EMERALD_BRIGHT, int(190 + 65 * surge))
        ud.polygon([(tx + 123, 214), (tx + 128, 219), (tx + 123, 224), (tx + 118, 219)], fill=d_col)
        ud.line([(tx + 134, 219), (tx + 216, 219)], fill=(*GOLD_DIM, 130), width=1)

        draw_tracked(ud, tx, 233, "SOFTWARE DEVELOPER | CREATOR | PROBLEM SOLVER", f_sub, (*PARCHMENT, 232), tracking=0.75)
        draw_tracked(ud, tx, 260, "A Developer's Journey Through the Clover Kingdom", f_quote, (*SAGE, 220), tracking=0.25)

        frame = Image.alpha_composite(frame, ui)
        frames.append(frame)

    out_path = OUT_DIR / "grimoire-hero.gif"
    size = save_optimized_gif(frames, out_path, duration_ms=duration_ms, colors=96, use_dither=False)
    print(f"Created {out_path.name}: {size / 1024:.1f} KB ({n_frames} frames @ {duration_ms}ms)")


def build_mana_divider_gif() -> None:
    w, h = 860, 40
    n_frames = 24
    duration_ms = 85

    frames: list[Image.Image] = []
    for i in range(n_frames):
        p = i / n_frames
        theta = p * math.tau
        im = Image.new("RGBA", (w, h), (*BG_VOID, 255))
        d = ImageDraw.Draw(im)

        # Fade-in/fade-out antique gold hairline
        cy = h // 2
        for x in range(36, w - 36):
            if abs(x - w // 2) < 28:
                continue
            dist = abs(x - w // 2) / (w * 0.46)
            alpha = int(max(0.0, 1.0 - dist ** 1.35) * 185)
            d.point((x, cy), fill=(*GOLD, alpha))
            d.point((x, cy + 1), fill=(*GOLD_DIM, alpha // 2))

        # Traveling symmetric emerald mana wisps sweeping outward from center
        sweep = (p * 370.0)
        fade = math.sin(p * math.pi)
        for sgn in (-1, 1):
            wx = w // 2 + sgn * (28 + sweep)
            if 28 < wx < w - 28:
                for tail in range(28):
                    tx = wx - sgn * tail
                    ta = int(fade * (1.0 - tail / 28.0) ** 1.6 * 210)
                    if ta > 5:
                        d.line([(tx, cy - 1), (tx, cy + 1)], fill=(*EMERALD_BRIGHT, ta))

        # Center subtle five-leaf clover crest
        pulse = 0.72 + 0.28 * math.sin(theta)
        r_ring = 14
        d.ellipse([(w // 2 - r_ring, cy - r_ring), (w // 2 + r_ring, cy + r_ring)], outline=(*GOLD_DIM, int(135 * pulse)), width=1)
        draw_five_leaf_clover(d, w // 2, cy, 10.5 + 0.8 * pulse, (*EMERALD, int(215 * pulse)), (*GOLD, 225), sw=1)
        frames.append(im)

    out_path = OUT_DIR / "mana-divider.gif"
    size = save_optimized_gif(frames, out_path, duration_ms=duration_ms, colors=64)
    print(f"Created {out_path.name}: {size / 1024:.1f} KB ({n_frames} frames @ {duration_ms}ms)")


def build_clover_seal_gif() -> None:
    size_px = 160
    n_frames = 28
    duration_ms = 90
    cx = cy = size_px / 2.0

    frames: list[Image.Image] = []
    for i in range(n_frames):
        p = i / n_frames
        theta = p * math.tau
        im = Image.new("RGBA", (size_px, size_px), (*BG_VOID, 255))

        glow = make_radial_glow(size_px, size_px, cx, cy, 48, 48, EMERALD, 0.26 + 0.12 * math.sin(theta))
        im = Image.alpha_composite(im, glow)
        d = ImageDraw.Draw(im)

        # Medallion wax seal base
        d.ellipse([(14, 14), (size_px - 14, size_px - 14)], fill=(*FOREST_DEEP, 255), outline=(*GOLD, 230), width=2)
        d.ellipse([(22, 22), (size_px - 22, size_px - 22)], outline=(*GOLD_DIM, 140), width=1)

        # Rotating rune ticks around seal rim (360 deg seamless loop!)
        for t in range(20):
            ang = theta + (t / 20.0) * math.tau
            r1 = 56 if t % 5 == 0 else 59
            r2 = 64
            d.line(
                [(cx + math.cos(ang) * r1, cy + math.sin(ang) * r1), (cx + math.cos(ang) * r2, cy + math.sin(ang) * r2)],
                fill=(*GOLD, 215 if t % 5 == 0 else 115),
                width=2 if t % 5 == 0 else 1,
            )

        # Counter-rotating emerald/anti-magic arcs
        start = math.degrees(-theta)
        d.arc([(28, 28), (size_px - 28, size_px - 28)], start=start, end=start + 70, fill=(*EMERALD_BRIGHT, 210), width=2)
        d.arc([(28, 28), (size_px - 28, size_px - 28)], start=start + 180, end=start + 250, fill=(*EMERALD, 165), width=2)

        # Breathing five-leaf clover center emblem
        pulse = 0.8 + 0.2 * math.sin(theta)
        draw_five_leaf_clover(d, cx, cy, 27 + 2 * pulse, (*EMERALD, 235), (*GOLD, 245), sw=1)
        frames.append(im)

    out_path = OUT_DIR / "clover-seal.gif"
    size = save_optimized_gif(frames, out_path, duration_ms=duration_ms, colors=64)
    print(f"Created {out_path.name}: {size / 1024:.1f} KB ({n_frames} frames @ {duration_ms}ms)")


def build_closing_gif() -> None:
    w, h = 760, 256
    n_frames = 22
    duration_ms = 125

    base = cover_crop(Image.open(CLOSING_RAW), w, h, x_bias=0.5, y_bias=0.6)
    scrim_arr = np.zeros((h, w, 4), dtype=np.uint8)
    xs = np.arange(w, dtype=np.float32)
    left_a = np.clip((1.0 - xs / (w * 0.62)), 0.0, 1.0) ** 1.3 * 218.0
    scrim_arr[..., 0] = 6
    scrim_arr[..., 1] = 10
    scrim_arr[..., 2] = 8
    scrim_arr[..., 3] = left_a[None, :].astype(np.uint8)
    left_scrim = Image.fromarray(scrim_arr, mode="RGBA")

    rng = random.Random(101)
    motes = [
        {
            "x": rng.uniform(w * 0.56, w * 0.90),
            "y": rng.uniform(h * 0.18, h * 0.86),
            "r": rng.uniform(1.1, 2.2),
            "phase": rng.uniform(0.0, math.tau),
            "col": rng.choice([EMERALD_BRIGHT, GOLD, PARCHMENT]),
        }
        for _ in range(16)
    ]

    f_msg = font(FONT_BOLD, 22)
    f_sub = font(FONT_ITALIC, 13)
    f_meta = font(FONT_REG, 9)

    frames: list[Image.Image] = []
    for i in range(n_frames):
        p = i / n_frames
        theta = p * math.tau
        frame = Image.alpha_composite(base, left_scrim)

        # Realistic warm candlelight flicker positioned near the brass candle on the right
        flicker = 0.72 + 0.22 * math.sin(theta * 3.0) + 0.10 * math.cos(theta * 5.0)
        candle_glow = make_radial_glow(w, h, w * 0.90, h * 0.52, 115, 92, (232, 184, 102), 0.20 * flicker)
        frame = Image.alpha_composite(frame, candle_glow)

        # Gentle emerald wisps rising above the closed Grimoire
        em_glow = make_radial_glow(w, h, w * 0.69, h * 0.56, 88, 66, EMERALD_BRIGHT, 0.14 + 0.08 * math.sin(theta))
        frame = Image.alpha_composite(frame, em_glow)

        ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        for m in motes:
            ph = m["phase"] + theta
            mx = m["x"] + math.sin(ph) * 7.0
            my = (m["y"] - p * 44.0) % h
            ma = int((0.22 + 0.65 * (0.5 + 0.5 * math.sin(ph))) * 220)
            rr = m["r"]
            d.ellipse([(mx - rr, my - rr), (mx + rr, my + rr)], fill=(*m["col"], ma))

        d.rectangle([(12, 12), (w - 13, h - 13)], outline=(*GOLD, 125), width=1)

        tx = 40
        draw_tracked(d, tx, 95, "THE JOURNEY HAS JUST BEGUN.", f_msg, (*PARCHMENT, 248), tracking=1.9)
        d.line([(tx, 130), (tx + 86, 130)], fill=(*GOLD, 215), width=1)
        draw_tracked(d, tx, 141, "Every commit is another page inscribed in the Grimoire.", f_sub, (*SAGE, 226), tracking=0.25)
        draw_tracked(d, tx, 170, "MIRZA ABUZAR BAIG  ·  GITHUB.COM/MIRZAABUZARBAIG", f_meta, (*GOLD, 195), tracking=1.15)

        frame = Image.alpha_composite(frame, ov)
        frames.append(frame)

    out_path = OUT_DIR / "closing-grimoire.gif"
    size = save_optimized_gif(frames, out_path, duration_ms=duration_ms, colors=64, use_dither=False)
    print(f"Created {out_path.name}: {size / 1024:.1f} KB ({n_frames} frames @ {duration_ms}ms)")


def main() -> None:
    build_hero_gif()
    build_mana_divider_gif()
    build_clover_seal_gif()
    build_closing_gif()
    print("All cinematic Grimoire GIFs generated in assets/grimoire/animations/.")


if __name__ == "__main__":
    main()
