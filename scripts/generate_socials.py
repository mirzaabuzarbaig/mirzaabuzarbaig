"""Generate matching cyberpunk SVG social/contact pills from config/profile.json."""

from __future__ import annotations

from common import (
    color_of,
    esc,
    load_profile,
    load_theme,
    reduced_motion_css,
    write_svg,
)


def _icon(key: str, color: str) -> str:
    if key == "github":
        return (
            f'<circle cx="24" cy="24" r="10" fill="none" stroke="{color}" stroke-width="1.8"/>'
            f'<path d="M 19 31 C 19 27 21 26 24 26 C 27 26 29 27 29 31" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<circle cx="24" cy="21" r="2.6" fill="{color}"/>'
        )
    if key == "connect" or key == "email":
        return (
            f'<rect x="14" y="17" width="20" height="14" rx="2.5" fill="none" stroke="{color}" stroke-width="1.8"/>'
            f'<path d="M 15 18 L 24 25 L 33 18" fill="none" stroke="{color}" stroke-width="1.8" stroke-linejoin="round"/>'
        )
    if key == "linkedin":
        return (
            f'<rect x="14" y="14" width="20" height="20" rx="3" fill="none" stroke="{color}" stroke-width="1.8"/>'
            f'<text x="24" y="29" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="800" fill="{color}">in</text>'
        )
    # Default external link / live demo icon
    return (
        f'<polygon points="24,13 33,18 33,29 24,34 15,29 15,18" fill="none" stroke="{color}" stroke-width="1.8"/>'
        f'<circle cx="24" cy="23.5" r="3" fill="{color}"/>'
    )


def build_social_badge(key: str, label: str, sublabel: str, accent_name: str, theme: dict) -> str:
    c = theme["colors"]
    f = theme["fonts"]
    accent = color_of(theme, accent_name, c["cyan"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 206 48" width="206" height="48" role="img" aria-label="{esc(label)} - {esc(sublabel)}">
  <title>{esc(label)} — {esc(sublabel)}</title>
  <defs>
    <linearGradient id="sb-{key}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["surface"]}"/>
      <stop offset="100%" stop-color="#070d1f"/>
    </linearGradient>
  </defs>
  <style>
    .pulse {{ animation: p 2.6s ease-in-out infinite; }}
    @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    {reduced_motion_css()}
  </style>
  <rect x="1.2" y="1.2" width="203.6" height="45.6" rx="10" fill="url(#sb-{key})" stroke="{accent}" stroke-opacity="0.72" stroke-width="1.3"/>
  <rect x="1.2" y="9" width="3.5" height="30" rx="1.5" fill="{accent}"/>
  {_icon(key, accent)}
  <text x="46" y="21" font-family="{f["mono"]}" font-size="11.5" font-weight="700" fill="{c["text"]}" letter-spacing="1.2">{esc(label)}</text>
  <text x="46" y="36" font-family="{f["sans"]}" font-size="10.5" fill="{c["muted"]}">{esc(sublabel)}</text>
  <circle cx="190" cy="24" r="3.2" fill="{accent}" class="pulse"/>
</svg>'''


def main() -> None:
    profile = load_profile()
    theme = load_theme()
    count = 0
    for key, info in profile.get("socials", {}).items():
        if info.get("url"):
            write_svg(
                f"social-{key}.svg",
                build_social_badge(key, info["label"], info["sublabel"], info.get("accent", "cyan"), theme),
            )
            count += 1
    for key, url in profile.get("optional_socials", {}).items():
        if url:
            write_svg(
                f"social-{key}.svg",
                build_social_badge(key, key.upper(), "Connect", "cyan", theme),
            )
            count += 1
    print(f"Generated {count} social badge SVGs.")


if __name__ == "__main__":
    main()
