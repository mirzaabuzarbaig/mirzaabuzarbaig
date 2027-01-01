"""Generate github-stats.svg, language-stats.svg, and activity-pulse.svg from live GitHub API data."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import urllib.error
from collections import Counter
from typing import Any

from common import (
    CONFIG_DIR,
    esc,
    github_get_json,
    hud_corners,
    load_profile,
    load_theme,
    reduced_motion_css,
    safe_fetch_user_and_repos,
    write_svg,
)

SNAPSHOT_PATH = CONFIG_DIR / "telemetry-snapshot.json"


def _load_snapshot() -> dict[str, Any] | None:
    if not SNAPSHOT_PATH.exists():
        return None
    try:
        data = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
        # Normalize lists of [key, val] into tuples
        data["monthly_commits"] = [(k, int(v)) for k, v in data.get("monthly_commits", [])]
        data["repo_commits"] = [(k, int(v)) for k, v in data.get("repo_commits", [])]
        return data
    except (OSError, ValueError):
        return None


def _save_snapshot(metrics: dict[str, Any], daily_counts: dict[str, int] | None = None) -> None:
    existing = _load_snapshot() or {}
    payload = {
        "updated": metrics["updated"],
        "source": metrics["source"],
        "public_repos": metrics["public_repos"],
        "stars": metrics["stars"],
        "forks": metrics["forks"],
        "followers": metrics["followers"],
        "following": metrics["following"],
        "created_label": metrics["created_label"],
        "total_commits_sampled": metrics["total_commits_sampled"],
        "languages": metrics["languages"],
        "monthly_commits": [list(p) for p in metrics["monthly_commits"]],
        "repo_commits": [list(p) for p in metrics["repo_commits"]],
        "daily_counts": daily_counts if daily_counts else existing.get("daily_counts", {}),
    }
    SNAPSHOT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def fetch_metrics(username: str, offline: bool = False) -> dict[str, Any]:
    """Gather real live GitHub statistics across public repos with snapshot fallback on rate limit."""
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    if offline:
        snap = _load_snapshot()
        if snap:
            return snap
        return {
            "source": "OFFLINE SNAPSHOT",
            "updated": today,
            "public_repos": 0,
            "stars": 0,
            "forks": 0,
            "followers": 0,
            "following": 1,
            "created_label": "OCT 2025",
            "languages": {},
            "monthly_commits": [],
            "repo_commits": [],
            "total_commits_sampled": 0,
        }

    user, repos = safe_fetch_user_and_repos(username)
    if not user or not repos:
        snap = _load_snapshot()
        if snap:
            print("GitHub API unavailable or rate-limited; using verified telemetry-snapshot.json")
            return snap
        raise RuntimeError(f"Could not fetch public GitHub profile for {username}")

    stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    forks = sum(int(r.get("forks_count", 0)) for r in repos)
    created_raw = user.get("created_at", "2025-10-13T00:00:00Z")[:10]
    try:
        created_dt = dt.date.fromisoformat(created_raw)
        created_label = created_dt.strftime("%b %Y").upper()
    except ValueError:
        created_label = created_raw

    # Byte-weighted language breakdown across all public repos
    lang_totals: Counter[str] = Counter()
    monthly_counts: Counter[str] = Counter()
    daily_counts: Counter[str] = Counter()
    repo_commit_rows: list[tuple[str, int]] = []
    total_commits = 0
    api_errors = 0

    for repo in repos:
        rname = repo.get("name", "")
        if not rname:
            continue
        try:
            langs = github_get_json(f"https://api.github.com/repos/{username}/{rname}/languages")
            if isinstance(langs, dict):
                for k, v in langs.items():
                    lang_totals[k] += int(v)
        except (urllib.error.URLError, TimeoutError, ValueError, OSError):
            api_errors += 1

        try:
            commits = github_get_json(f"https://api.github.com/repos/{username}/{rname}/commits?per_page=100")
            if isinstance(commits, list):
                cnt = len(commits)
                repo_commit_rows.append((rname, cnt))
                total_commits += cnt
                for item in commits:
                    full_date = item.get("commit", {}).get("author", {}).get("date", "")[:10]
                    if len(full_date) == 10:
                        monthly_counts[full_date[:7]] += 1
                        daily_counts[full_date] += 1
        except (urllib.error.URLError, TimeoutError, ValueError, OSError):
            api_errors += 1

    # Guard against partial/rate-limited responses overwriting valid cached stats
    if api_errors > 0 and not lang_totals:
        snap = _load_snapshot()
        if snap:
            print("GitHub API rate-limited during repo scan; using verified telemetry-snapshot.json")
            return snap

    repo_commit_rows.sort(key=lambda pair: pair[1], reverse=True)
    # Build contiguous last 12 months window ending at latest active month (or current UTC month)
    latest_ym = max(monthly_counts.keys()) if monthly_counts else today[:7]
    ly, lm = int(latest_ym[:4]), int(latest_ym[5:7])
    months: list[tuple[str, int]] = []
    for offset in range(11, -1, -1):
        m = lm - offset
        y = ly
        while m <= 0:
            m += 12
            y -= 1
        key = f"{y:04d}-{m:02d}"
        months.append((key, monthly_counts.get(key, 0)))

    metrics = {
        "source": "GITHUB REST API",
        "updated": today,
        "public_repos": int(user.get("public_repos", len(repos))),
        "stars": stars,
        "forks": forks,
        "followers": int(user.get("followers", 0)),
        "following": int(user.get("following", 0)),
        "created_label": created_label,
        "languages": dict(lang_totals.most_common(6)),
        "monthly_commits": months,
        "repo_commits": repo_commit_rows[:5],
        "total_commits_sampled": total_commits,
    }
    if api_errors == 0 and lang_totals and total_commits > 0:
        _save_snapshot(metrics, dict(daily_counts))
    return metrics


def build_github_stats_svg(metrics: dict[str, Any], theme: dict[str, Any], profile: dict[str, Any]) -> str:
    c = theme["colors"]
    f = theme["fonts"]

    tiles = [
        ("PUBLIC REPOS", str(metrics["public_repos"]), c["cyan"]),
        ("COMMITS (REPOS)", str(metrics["total_commits_sampled"]), c["mint"]),
        ("STARS RECEIVED", str(metrics["stars"]), c["violet"]),
        ("FORKS", str(metrics["forks"]), c["blue"]),
        ("FOLLOWERS / FOLLOWING", f'{metrics["followers"]} / {metrics["following"]}', c["sky"]),
        ("ACTIVE SINCE", metrics["created_label"], c["magenta"]),
    ]

    tile_els = []
    for idx, (label, value, col) in enumerate(tiles):
        col_i = idx % 2
        row_i = idx // 2
        tx = 28 + col_i * 246
        ty = 64 + row_i * 58
        tile_els.append(
            f'<g transform="translate({tx}, {ty})">'
            f'<rect width="234" height="48" rx="9" fill="#081022" stroke="{col}" stroke-opacity="0.38" stroke-width="1.1"/>'
            f'<rect x="0" y="9" width="3.5" height="30" rx="1.5" fill="{col}"/>'
            f'<text x="16" y="20" font-family="{f["mono"]}" font-size="9.5" fill="{c["muted"]}" letter-spacing="1.2">{esc(label)}</text>'
            f'<text x="16" y="39" font-family="{f["sans"]}" font-size="18.5" font-weight="800" fill="{c["text"]}">{esc(value)}</text>'
            f"</g>"
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 536 264" width="536" height="264" role="img" aria-label="Live GitHub profile statistics">
  <title>GitHub Statistics — {esc(profile["handle"])}</title>
  <desc>Live public repository, commit, star, fork, and follower metrics from the GitHub API.</desc>
  <defs>
    <linearGradient id="stBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["surface"]}"/>
      <stop offset="100%" stop-color="#090d20"/>
    </linearGradient>
    <linearGradient id="stBorder" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.8"/>
    </linearGradient>
  </defs>
  <style>
    .live-dot {{ animation: blink 2.2s ease-in-out infinite; }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    {reduced_motion_css()}
  </style>
  <rect x="1.5" y="1.5" width="533" height="261" rx="16" fill="url(#stBg)" stroke="url(#stBorder)" stroke-width="1.5"/>
  <text x="28" y="36" font-family="{f["mono"]}" font-size="12.5" font-weight="700" fill="{c["cyan"]}" letter-spacing="1.8">GITHUB_TELEMETRY.LOG</text>
  <circle cx="496" cy="31" r="4" fill="{c["mint"]}" class="live-dot"/>
  <line x1="28" y1="49" x2="508" y2="49" stroke="{c["border"]}" stroke-width="1"/>
  {"".join(tile_els)}
  <text x="28" y="248" font-family="{f["mono"]}" font-size="9.5" fill="{c["muted"]}" letter-spacing="1">SRC: {esc(metrics["source"])}  •  SYNCED: {esc(metrics["updated"])}</text>
  {hud_corners(12, 12, 512, 240, size=10, stroke=c["cyan"], stroke_width=1.2, opacity=0.55)}
</svg>'''


def build_language_stats_svg(metrics: dict[str, Any], theme: dict[str, Any], profile: dict[str, Any]) -> str:
    c = theme["colors"]
    f = theme["fonts"]
    lang_colors = theme.get("language_colors", {})
    langs: dict[str, int] = metrics["languages"]
    total = sum(langs.values()) or 1

    # Stacked top proportion bar
    bar_x = 28
    bar_w = 480
    stacked = []
    cur_x = float(bar_x)
    for lang, val in langs.items():
        seg_w = max(4.0, (val / total) * bar_w)
        col = lang_colors.get(lang, c["cyan"])
        stacked.append(f'<rect x="{cur_x:.1f}" y="68" width="{seg_w:.1f}" height="14" fill="{col}"/>')
        cur_x += seg_w

    # Individual animated horizontal bars
    rows = []
    for idx, (lang, val) in enumerate(langs.items()):
        pct = (val / total) * 100.0
        col = lang_colors.get(lang, c["cyan"])
        ry = 104 + idx * 23
        fill_w = max(6.0, (pct / 100.0) * 280.0)
        delay = f"{idx * 0.14:.2f}s"
        rows.append(
            f'<circle cx="34" cy="{ry - 4}" r="3.5" fill="{col}"/>'
            f'<text x="46" y="{ry}" font-family="{f["mono"]}" font-size="11" font-weight="600" fill="{c["text"]}">{esc(lang)}</text>'
            f'<rect x="166" y="{ry - 9}" width="280" height="8" rx="4" fill="#0d172e"/>'
            f'<rect x="166" y="{ry - 9}" width="{fill_w:.1f}" height="8" rx="4" fill="{col}" class="lang-bar" style="animation-delay:{delay};"/>'
            f'<text x="508" y="{ry}" text-anchor="end" font-family="{f["mono"]}" font-size="10.8" fill="{c["text_soft"]}">{pct:.1f}%</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 536 264" width="536" height="264" role="img" aria-label="Language distribution across public repositories">
  <title>Language Matrix — {esc(profile["handle"])}</title>
  <desc>Byte-weighted programming language share across all public GitHub repositories.</desc>
  <defs>
    <linearGradient id="lgBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["surface"]}"/>
      <stop offset="100%" stop-color="#0b0920"/>
    </linearGradient>
    <linearGradient id="lgBorder" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["violet"]}" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="{c["cyan"]}" stop-opacity="0.8"/>
    </linearGradient>
    <clipPath id="stackClip">
      <rect x="28" y="68" width="480" height="14" rx="7"/>
    </clipPath>
  </defs>
  <style>
    .lang-bar {{
      transform-origin: 166px center;
      animation: growX 0.9s ease-out both;
    }}
    @keyframes growX {{
      from {{ transform: scaleX(0.18); opacity: 0.65; }}
      to {{ transform: scaleX(1); opacity: 1; }}
    }}
    {reduced_motion_css(".lang-bar { transform: scaleX(1) !important; opacity: 1 !important; }")}
  </style>
  <rect x="1.5" y="1.5" width="533" height="261" rx="16" fill="url(#lgBg)" stroke="url(#lgBorder)" stroke-width="1.5"/>
  <text x="28" y="36" font-family="{f["mono"]}" font-size="12.5" font-weight="700" fill="{c["violet"]}" letter-spacing="1.8">LANGUAGE_MATRIX.DAT</text>
  <text x="508" y="36" text-anchor="end" font-family="{f["mono"]}" font-size="10" fill="{c["muted"]}">BYTE WEIGHTED</text>
  <line x1="28" y1="49" x2="508" y2="49" stroke="{c["border"]}" stroke-width="1"/>
  <g clip-path="url(#stackClip)">
    <rect x="28" y="68" width="480" height="14" fill="#0d172e"/>
    {"".join(stacked)}
  </g>
  {"".join(rows)}
  <text x="28" y="248" font-family="{f["mono"]}" font-size="9.5" fill="{c["muted"]}" letter-spacing="1">ALL PUBLIC REPOS  •  SYNCED: {esc(metrics["updated"])}</text>
  {hud_corners(12, 12, 512, 240, size=10, stroke=c["violet"], stroke_width=1.2, opacity=0.55)}
</svg>'''


def build_activity_pulse_svg(metrics: dict[str, Any], theme: dict[str, Any], profile: dict[str, Any]) -> str:
    c = theme["colors"]
    f = theme["fonts"]
    months: list[tuple[str, int]] = metrics["monthly_commits"]
    repo_rows: list[tuple[str, int]] = metrics["repo_commits"]

    max_val = max((v for _, v in months), default=1) or 1
    chart_x = 46
    chart_y = 66
    chart_w = 640
    chart_h = 132
    step_x = chart_w / max(1, len(months) - 1)

    pts = []
    bars = []
    dots = []
    labels = []
    for idx, (ym, val) in enumerate(months):
        px = chart_x + idx * step_x
        ratio = val / max_val
        py = chart_y + chart_h - ratio * (chart_h - 16)
        pts.append(f"{px:.1f},{py:.1f}")
        bar_h = max(3.0, ratio * (chart_h - 16))
        bars.append(
            f'<rect x="{px - 10:.1f}" y="{chart_y + chart_h - bar_h:.1f}" width="20" height="{bar_h:.1f}" '
            f'rx="4" fill="{c["blue"]}" fill-opacity="0.22" stroke="{c["cyan"]}" stroke-opacity="0.35" stroke-width="0.8"/>'
        )
        col = c["mint"] if val == max_val and val > 0 else c["cyan"]
        dots.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.2" fill="{col}" stroke="{c["bg_void"]}" stroke-width="1.5"/>')
        if val > 0:
            dots.append(
                f'<text x="{px:.1f}" y="{py - 9:.1f}" text-anchor="middle" font-family="{f["mono"]}" font-size="9.5" font-weight="700" fill="{c["text"]}">{val}</text>'
            )
        m_lbl = ym[2:]  # YY-MM
        labels.append(
            f'<text x="{px:.1f}" y="{chart_y + chart_h + 18}" text-anchor="middle" font-family="{f["mono"]}" font-size="9" fill="{c["muted"]}">{m_lbl}</text>'
        )

    line_d = "M " + " L ".join(pts)
    area_d = f"{line_d} L {chart_x + chart_w:.1f},{chart_y + chart_h} L {chart_x:.1f},{chart_y + chart_h} Z"

    # Right panel: Top active repositories (real commit counts from REST API)
    max_rc = max((cnt for _, cnt in repo_rows), default=1) or 1
    repo_els = []
    for idx, (rname, cnt) in enumerate(repo_rows):
        ry = 86 + idx * 28
        bw = max(6.0, (cnt / max_rc) * 185.0)
        disp_name = rname if len(rname) <= 22 else rname[:20] + ".."
        col = [c["cyan"], c["violet"], c["blue"], c["mint"], c["magenta"]][idx % 5]
        repo_els.append(
            f'<text x="738" y="{ry}" font-family="{f["mono"]}" font-size="10.5" font-weight="600" fill="{c["text"]}">{esc(disp_name)}</text>'
            f'<text x="1062" y="{ry}" text-anchor="end" font-family="{f["mono"]}" font-size="10" fill="{col}">{cnt} commits</text>'
            f'<rect x="738" y="{ry + 6}" width="324" height="5" rx="2.5" fill="#0e1830"/>'
            f'<rect x="738" y="{ry + 6}" width="{bw * 1.75:.1f}" height="5" rx="2.5" fill="{col}"/>'
        )

    # Horizontal gridlines
    gridlines = "".join(
        f'<line x1="{chart_x}" y1="{chart_y + g * (chart_h / 3):.1f}" x2="{chart_x + chart_w}" y2="{chart_y + g * (chart_h / 3):.1f}" stroke="{c["grid_line"]}" stroke-width="1" stroke-dasharray="3 5"/>'
        for g in range(4)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 250" width="1100" height="250" role="img" aria-label="Contribution activity visualization">
  <title>Contribution Activity Pulse — {esc(profile["handle"])}</title>
  <desc>Monthly public commit activity and per-repository commit distribution sourced from GitHub API.</desc>
  <defs>
    <linearGradient id="apBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="100%" stop-color="#0b0920"/>
    </linearGradient>
    <linearGradient id="apBorder" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.8"/>
      <stop offset="50%" stop-color="{c["blue"]}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.8"/>
    </linearGradient>
    <linearGradient id="apArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.3"/>
      <stop offset="100%" stop-color="{c["violet"]}" stop-opacity="0.0"/>
    </linearGradient>
    <linearGradient id="apLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c["cyan"]}"/>
      <stop offset="50%" stop-color="{c["blue"]}"/>
      <stop offset="100%" stop-color="{c["violet"]}"/>
    </linearGradient>
  </defs>
  <style>
    .ap-path {{
      stroke-dasharray: 1200;
      stroke-dashoffset: 1200;
      animation: drawPath 2.2s ease-out forwards;
    }}
    @keyframes drawPath {{
      to {{ stroke-dashoffset: 0; }}
    }}
    {reduced_motion_css(".ap-path { stroke-dashoffset: 0 !important; }")}
  </style>

  <rect x="2" y="2" width="1096" height="246" rx="18" fill="url(#apBg)" stroke="url(#apBorder)" stroke-width="1.6"/>
  <text x="32" y="36" font-family="{f["mono"]}" font-size="13" font-weight="700" fill="{c["cyan"]}" letter-spacing="2">ACTIVITY_PULSE // COMMIT VELOCITY</text>
  <text x="1068" y="36" text-anchor="end" font-family="{f["mono"]}" font-size="10.5" fill="{c["muted"]}" letter-spacing="1.4">PUBLIC COMMITS (LAST 12M)  •  {esc(metrics["updated"])}</text>
  <line x1="32" y1="49" x2="1068" y2="49" stroke="{c["border"]}" stroke-width="1"/>

  <!-- Left chart -->
  {gridlines}
  {"".join(bars)}
  <path d="{area_d}" fill="url(#apArea)"/>
  <path d="{line_d}" fill="none" stroke="url(#apLine)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" opacity="0.32"/>
  <path d="{line_d}" fill="none" stroke="url(#apLine)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" class="ap-path"/>
  {"".join(dots)}
  {"".join(labels)}

  <!-- Divider -->
  <line x1="712" y1="62" x2="712" y2="226" stroke="{c["border"]}" stroke-width="1"/>

  <!-- Right repo breakdown -->
  <text x="738" y="68" font-family="{f["mono"]}" font-size="10.5" font-weight="700" fill="{c["violet"]}" letter-spacing="1.6">TOP ACTIVE REPOSITORIES</text>
  {"".join(repo_els)}

  {hud_corners(14, 14, 1072, 222, size=12, stroke=c["cyan"], stroke_width=1.4, opacity=0.55)}
</svg>'''


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate live GitHub stats & activity SVG assets.")
    parser.add_argument("--offline", action="store_true", help="Skip GitHub API requests.")
    args = parser.parse_args()

    profile = load_profile()
    theme = load_theme()
    metrics = fetch_metrics(profile["username"], offline=args.offline)
    write_svg("github-stats.svg", build_github_stats_svg(metrics, theme, profile))
    write_svg("language-stats.svg", build_language_stats_svg(metrics, theme, profile))
    write_svg("activity-pulse.svg", build_activity_pulse_svg(metrics, theme, profile))
    print(f"Generated github-stats.svg, language-stats.svg, activity-pulse.svg ({metrics['total_commits_sampled']} commits sampled).")


if __name__ == "__main__":
    main()
