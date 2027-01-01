# Profile Architecture & Maintenance Guide

This repository powers the custom cyberpunk GitHub Profile README for **Mirza Abuzar Baig** (`@mirzaabuzarbaig`).

Every graphic in `assets/` is generated from centralized JSON configuration files in `config/` using zero-dependency Python 3 scripts in `scripts/` (with optional Pillow only if re-optimizing the portrait JPEG).

## Directory Structure

```text
.
├── README.md                          # Main GitHub Profile README
├── config/
│   ├── profile.json                   # Identity, bio, typing lines, terminal prompt, socials
│   ├── projects.json                  # Featured projects (VOYA AI, Agentic RAG, FoodForAll) & other repos
│   ├── tech-stack.json                # Verified categorized technology stack
│   └── theme.json                     # Cyberpunk color palette, fonts, language colors
├── scripts/
│   ├── common.py                      # Shared loaders, SVG escaping, HUD helpers, GitHub API client
│   ├── generate_hero.py               # Hero banner, typing intro, section divider, terminal footer
│   ├── generate_identity.py           # Vector avatar, framed illustrated avatar, identity telemetry card
│   ├── generate_tech_stack.py         # Animated technology stack matrix
│   ├── generate_projects.py           # Animated project showcase cards
│   ├── generate_socials.py            # Matching neon social/contact badges
│   ├── generate_stats.py              # Live GitHub API stats, language share & activity pulse
│   ├── generate_snake.py              # Custom cyberpunk contribution snake (GraphQL + REST fallback)
│   ├── generate_all.py                # Master generator runner
│   └── verify_profile.py              # Automated XML, link, security & reduced-motion checker
├── assets/                            # Generated SVGs and custom illustrated portrait
└── .github/workflows/
    ├── update-profile.yml             # Scheduled (12h) refresh of all SVG assets & verification
    └── snake.yml                      # Dedicated contribution snake workflow (custom + Platane/snk)
```

## Customization

### Adding Social Links (LinkedIn, Email, Twitter, Portfolio)
Edit `config/profile.json` under `optional_socials`:

```json
"optional_socials": {
  "linkedin": "https://www.linkedin.com/in/your-handle",
  "email": "mailto:you@example.com",
  "twitter": "https://x.com/your-handle",
  "portfolio": "https://your-site.com"
}
```

Then run:
```bash
python scripts/generate_socials.py
```
And add matching clickable `<a href="...">` badge links in the **Connect** section of `README.md`.

### Updating Featured Projects or Tech Stack
Edit `config/projects.json` or `config/tech-stack.json`, then regenerate:
```bash
python scripts/generate_all.py
python scripts/verify_profile.py
```

### Offline Regeneration
To rebuild all layout/static SVGs without calling the GitHub API:
```bash
python scripts/generate_all.py --offline
```

## GitHub Compatibility & Accessibility
- **Zero JavaScript**: All animations use GitHub-supported CSS `@keyframes` and SVG SMIL (`<animate>`, `<animateMotion>`).
- **Reduced Motion**: Every SVG embeds `@media (prefers-reduced-motion: reduce)` to pause or hide continuous motion.
- **No external fonts or blocked CSS**: Uses system monospace and geometric sans font stacks.
- **Live Data Only**: GitHub stats, language weights, commit activity, and the contribution snake pull strictly from GitHub's GraphQL/REST APIs (with no fabricated metrics).

## Workflows Setup Note
After pushing to `mirzaabuzarbaig/mirzaabuzarbaig`:
1. Open **Settings → Actions → General → Workflow permissions**.
2. Select **Read and write permissions** so the bot can commit refreshed SVGs to `main` (and publish the optional Platane/snk output branch).
3. Manually trigger **Update Profile Telemetry & Snake** once from the **Actions** tab to confirm everything runs green.
