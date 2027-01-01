"""Shared helpers for generating cyberpunk GitHub profile SVG assets."""

from __future__ import annotations

import html
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT_DIR / "config"
ASSETS_DIR = ROOT_DIR / "assets"


def load_json(name: str) -> dict[str, Any]:
    path = CONFIG_DIR / name
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def load_profile() -> dict[str, Any]:
    return load_json("profile.json")


def load_projects() -> dict[str, Any]:
    return load_json("projects.json")


def load_tech_stack() -> dict[str, Any]:
    return load_json("tech-stack.json")


def load_theme() -> dict[str, Any]:
    return load_json("theme.json")


def esc(text: Any) -> str:
    """Safely escape text for SVG/XML nodes and attributes."""
    return html.escape(str(text), quote=True)


def write_svg(filename: str, content: str) -> Path:
    """Write an SVG file to assets/ with UTF-8 encoding."""
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    out = ASSETS_DIR / filename
    out.write_text(content.strip() + "\n", encoding="utf-8")
    return out


def wrap_text(text: str, max_chars: int) -> list[str]:
    """Simple word-wrapper for crisp SVG multi-line text."""
    words = text.split()
    if not words:
        return []
    lines: list[str] = []
    cur = words[0]
    for word in words[1:]:
        if len(cur) + 1 + len(word) <= max_chars:
            cur += " " + word
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    return lines


def estimate_text_width(text: str, font_size: float, mono: bool = True) -> float:
    """Approximate pixel width for badge/pill sizing without external fonts."""
    factor = 0.62 if mono else 0.54
    return len(text) * font_size * factor


def color_of(theme: dict[str, Any], name: str, fallback: str = "#00f0ff") -> str:
    return theme.get("colors", {}).get(name, fallback)


def hud_corners(
    x: float,
    y: float,
    w: float,
    h: float,
    size: float = 14,
    stroke: str = "#00f0ff",
    stroke_width: float = 2,
    opacity: float = 0.9,
) -> str:
    """Return 4 L-shaped HUD corner brackets for a rectangle."""
    x2 = x + w
    y2 = y + h
    return (
        f'<g fill="none" stroke="{stroke}" stroke-width="{stroke_width}" '
        f'stroke-linecap="square" opacity="{opacity}">'
        f'<path d="M {x} {y + size} L {x} {y} L {x + size} {y}"/>'
        f'<path d="M {x2 - size} {y} L {x2} {y} L {x2} {y + size}"/>'
        f'<path d="M {x} {y2 - size} L {x} {y2} L {x + size} {y2}"/>'
        f'<path d="M {x2 - size} {y2} L {x2} {y2} L {x2} {y2 - size}"/>'
        f"</g>"
    )


def reduced_motion_css(extra_rules: str = "") -> str:
    """Standard reduced-motion CSS block included in every animated SVG."""
    return (
        "@media (prefers-reduced-motion: reduce) {"
        "  *, *::before, *::after {"
        "    animation: none !important;"
        "    transition: none !important;"
        "  }"
        f"  {extra_rules}"
        "}"
    )


def github_get_json(url: str, token: str | None = None, timeout: int = 15) -> Any:
    """Perform a GitHub REST API GET request using stdlib urllib."""
    headers = {
        "User-Agent": "mirza-profile-generator/1.0",
        "Accept": "application/vnd.github+json",
    }
    tok = token or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        headers["Authorization"] = f"Bearer {tok}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def github_graphql(query: str, variables: dict[str, Any], token: str | None = None, timeout: int = 20) -> dict[str, Any]:
    """Perform a GitHub GraphQL request using stdlib urllib."""
    tok = token or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not tok:
        raise RuntimeError("No GITHUB_TOKEN available for GraphQL query.")
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "User-Agent": "mirza-profile-generator/1.0",
            "Authorization": f"Bearer {tok}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def safe_fetch_user_and_repos(username: str) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
    """Fetch public user profile and repositories, returning (None, []) on network failure."""
    try:
        user = github_get_json(f"https://api.github.com/users/{username}")
        repos = github_get_json(f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated")
        if not isinstance(repos, list):
            repos = []
        return user, repos
    except (urllib.error.URLError, TimeoutError, ValueError, OSError):
        return None, []
