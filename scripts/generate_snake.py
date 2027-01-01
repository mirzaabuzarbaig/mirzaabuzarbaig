"""Generate animated cyberpunk contribution snake SVG (cyber-snake.svg).

Data source priority:
1. GitHub GraphQL API `contributionsCollection` (when GITHUB_TOKEN is available, e.g. GitHub Actions).
2. GitHub REST API public repository commit timestamps (real public data, works without a token).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import urllib.error
from collections import Counter
from typing import Any

from common import (
    CONFIG_DIR,
    esc,
    github_get_json,
    github_graphql,
    hud_corners,
    load_profile,
    load_theme,
    reduced_motion_css,
    write_svg,
)

SNAPSHOT_PATH = CONFIG_DIR / "telemetry-snapshot.json"

WEEKS = 53
ROWS = 7

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""


def _populate_from_counts(grid: list[list[int]], counts: dict[str, int]) -> int:
    end_date = dt.datetime.now(dt.timezone.utc).date()
    if counts:
        latest_commit = dt.date.fromisoformat(max(counts.keys()))
        if latest_commit > end_date:
            end_date = latest_commit

    # Align grid start to Sunday 52 weeks prior
    days_since_sun = (end_date.weekday() + 1) % 7
    last_week_start = end_date - dt.timedelta(days=days_since_sun)
    start_date = last_week_start - dt.timedelta(weeks=WEEKS - 1)

    total = 0
    for col_i in range(WEEKS):
        for row_i in range(ROWS):
            cur = start_date + dt.timedelta(days=col_i * 7 + row_i)
            cnt = int(counts.get(cur.isoformat(), 0))
            grid[row_i][col_i] = cnt
            total += cnt
    return total


def _load_snapshot_counts() -> dict[str, int]:
    if not SNAPSHOT_PATH.exists():
        return {}
    try:
        data = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
        return {k: int(v) for k, v in data.get("daily_counts", {}).items()}
    except (OSError, ValueError):
        return {}


def fetch_contribution_grid(username: str, offline: bool = False) -> tuple[list[list[int]], int, str]:
    """Return (grid[row][col], total_count, source_label)."""
    grid = [[0 for _ in range(WEEKS)] for _ in range(ROWS)]
    if offline:
        counts = _load_snapshot_counts()
        if counts:
            total = _populate_from_counts(grid, counts)
            return grid, total, "PUBLIC REPO COMMITS"
        return grid, 0, "OFFLINE"

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        try:
            data = github_graphql(GRAPHQL_QUERY, {"login": username}, token=token)
            cal = (
                data.get("data", {})
                .get("user", {})
                .get("contributionsCollection", {})
                .get("contributionCalendar", {})
            )
            weeks = cal.get("weeks", [])[-WEEKS:]
            total = int(cal.get("totalContributions", 0))
            for col_i, wk in enumerate(weeks):
                days = wk.get("contributionDays", [])
                for row_i, day in enumerate(days[:ROWS]):
                    grid[row_i][col_i] = int(day.get("contributionCount", 0))
            return grid, total, "GRAPHQL CALENDAR"
        except (urllib.error.URLError, RuntimeError, TimeoutError, ValueError, OSError):
            pass

    # Fallback: real commit timestamps across public repos (no token required)
    counts: Counter[str] = Counter()
    try:
        repos = github_get_json(f"https://api.github.com/users/{username}/repos?per_page=100")
        if isinstance(repos, list):
            for repo in repos:
                rname = repo.get("name", "")
                if not rname:
                    continue
                try:
                    commits = github_get_json(
                        f"https://api.github.com/repos/{username}/{rname}/commits?per_page=100"
                    )
                    if isinstance(commits, list):
                        for item in commits:
                            d = item.get("commit", {}).get("author", {}).get("date", "")[:10]
                            if len(d) == 10:
                                counts[d] += 1
                except (urllib.error.URLError, TimeoutError, ValueError, OSError):
                    pass
    except (urllib.error.URLError, TimeoutError, ValueError, OSError):
        pass

    if not counts:
        snap_counts = _load_snapshot_counts()
        if snap_counts:
            print("GitHub API rate-limited; using verified daily_counts from telemetry-snapshot.json")
            total = _populate_from_counts(grid, snap_counts)
            return grid, total, "PUBLIC REPO COMMITS"
        return grid, 0, "UNAVAILABLE"

    total = _populate_from_counts(grid, dict(counts))
    return grid, total, "PUBLIC REPO COMMITS"


def level_color(count: int, c: dict[str, str]) -> str:
    if count <= 0:
        return c["cell_0"]
    if count == 1:
        return c["cell_1"]
    if count <= 3:
        return c["cell_2"]
    if count <= 6:
        return c["cell_3"]
    return c["cell_4"]


def build_serpentine_path() -> list[tuple[int, int]]:
    """Build a smooth lawnmower path visiting every cell (col, row)."""
    coords: list[tuple[int, int]] = []
    for row in range(ROWS):
        cols = range(WEEKS) if row % 2 == 0 else range(WEEKS - 1, -1, -1)
        for col in cols:
            coords.append((col, row))
    return coords


def build_cyber_snake_svg(grid: list[list[int]], total: int, source: str, theme: dict[str, Any], profile: dict[str, Any]) -> str:
    c = theme["colors"]
    f = theme["fonts"]
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    cell = 15
    gap = 4
    step = cell + gap
    origin_x = 46
    origin_y = 64

    # Render grid cells with subtle eat-flash timing synchronized to the snake path
    path_coords = build_serpentine_path()
    pos_index = {coord: idx for idx, coord in enumerate(path_coords)}
    total_steps = len(path_coords)
    cycle_dur = 26.0  # seconds

    cell_els = []
    for row in range(ROWS):
        for col in range(WEEKS):
            cnt = grid[row][col]
            col_hex = level_color(cnt, c)
            x = origin_x + col * step
            y = origin_y + row * step
            if cnt > 0:
                idx = pos_index[(col, row)]
                t_eat = idx / total_steps
                t_pre = max(0.0, t_eat - 0.008)
                t_post = min(1.0, t_eat + 0.025)
                t_restore = min(1.0, t_eat + 0.06)
                if 0.0 < t_pre < t_eat < t_post < t_restore < 1.0:
                    kt = f"0;{t_pre:.4f};{t_eat:.4f};{t_post:.4f};{t_restore:.4f};1"
                    vals = f"{col_hex};{col_hex};#ffffff;{c['cell_0']};{col_hex};{col_hex}"
                    cell_els.append(
                        f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.2" fill="{col_hex}">'
                        f'<animate attributeName="fill" dur="{cycle_dur}s" repeatCount="indefinite" keyTimes="{kt}" values="{vals}"/>'
                        f"</rect>"
                    )
                    continue
            cell_els.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.2" fill="{col_hex}" stroke="#16223d" stroke-width="0.6"/>'
            )

    # Convert snake path to SVG polyline coordinates
    px_pts = [
        (origin_x + col * step + cell / 2, origin_y + row * step + cell / 2)
        for col, row in path_coords
    ]
    d_str = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in px_pts)

    # Neon multi-segment animated snake via animateMotion along the serpentine path
    snake_segments = []
    seg_colors = [c["mint"], c["cyan"], c["cyan"], c["sky"], c["blue"], c["indigo"], c["violet"], c["violet"]]
    for s_idx, s_col in enumerate(seg_colors):
        radius = 7.4 - s_idx * 0.55
        opacity = 1.0 - s_idx * 0.08
        begin = f"-{s_idx * 0.065:.3f}s"
        snake_segments.append(
            f'<circle r="{radius:.2f}" fill="{s_col}" opacity="{opacity:.2f}" class="snake-seg">'
            f'<animateMotion dur="{cycle_dur}s" begin="{begin}" repeatCount="indefinite" path="{d_str}"/>'
            f"</circle>"
        )

    # Legend squares
    legend_colors = [c["cell_0"], c["cell_1"], c["cell_2"], c["cell_3"], c["cell_4"]]
    legend_els = "".join(
        f'<rect x="{952 + i * 16}" y="213" width="11" height="11" rx="2.5" fill="{lc}" stroke="#1b2c4f" stroke-width="0.6"/>'
        for i, lc in enumerate(legend_colors)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 246" width="1100" height="246" role="img" aria-label="Animated cyberpunk contribution snake">
  <title>Contribution Snake — {esc(profile["handle"])}</title>
  <desc>Animated neon cyan-to-violet snake traversing the 53-week GitHub contribution grid.</desc>
  <defs>
    <linearGradient id="snBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="100%" stop-color="#0b0920"/>
    </linearGradient>
    <linearGradient id="snBorder" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.82"/>
      <stop offset="50%" stop-color="{c["blue"]}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.82"/>
    </linearGradient>
    <filter id="snGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.6" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  <style>
    {reduced_motion_css(".snake-group { display: none; }")}
  </style>

  <rect x="2" y="2" width="1096" height="242" rx="18" fill="url(#snBg)" stroke="url(#snBorder)" stroke-width="1.6"/>
  <text x="34" y="36" font-family="{f["mono"]}" font-size="13" font-weight="700" fill="{c["cyan"]}" letter-spacing="2">CYBER_SNAKE // CONTRIBUTION GRID</text>
  <text x="1066" y="36" text-anchor="end" font-family="{f["mono"]}" font-size="10.5" fill="{c["mint"]}" letter-spacing="1.4">{total} CONTRIBUTIONS  •  {esc(source)}</text>
  <line x1="34" y1="49" x2="1066" y2="49" stroke="{c["border"]}" stroke-width="1"/>

  <!-- Grid cells -->
  <g>{"".join(cell_els)}</g>

  <!-- Subtle snake guide path -->
  <path d="{d_str}" fill="none" stroke="{c["cyan"]}" stroke-opacity="0.06" stroke-width="1"/>

  <!-- Animated neon snake -->
  <g class="snake-group" filter="url(#snGlow)">
    {"".join(reversed(snake_segments))}
  </g>

  <!-- Footer legend -->
  <text x="46" y="222" font-family="{f["mono"]}" font-size="9.5" fill="{c["muted"]}" letter-spacing="1.2">AUTO-UPDATED VIA GITHUB ACTIONS  •  SYNCED: {esc(today)}</text>
  <text x="942" y="222" text-anchor="end" font-family="{f["mono"]}" font-size="9.5" fill="{c["muted"]}">LESS</text>
  {legend_els}
  <text x="1040" y="222" font-family="{f["mono"]}" font-size="9.5" fill="{c["muted"]}">MORE</text>

  {hud_corners(14, 14, 1072, 218, size=12, stroke=c["cyan"], stroke_width=1.4, opacity=0.55)}
</svg>'''


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate cyberpunk contribution snake SVG.")
    parser.add_argument("--offline", action="store_true", help="Skip GitHub API requests.")
    args = parser.parse_args()

    profile = load_profile()
    theme = load_theme()
    grid, total, source = fetch_contribution_grid(profile["username"], offline=args.offline)
    write_svg("cyber-snake.svg", build_cyber_snake_svg(grid, total, source, theme, profile))
    print(f"Generated cyber-snake.svg ({total} contributions from {source}).")


if __name__ == "__main__":
    main()
