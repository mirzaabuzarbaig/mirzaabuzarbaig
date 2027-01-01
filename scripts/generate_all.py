"""Master generator script for all custom GitHub profile SVG assets."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Ensure scripts/ imports resolve whether invoked from repo root or scripts/
SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import generate_hero
import generate_identity
import generate_projects
import generate_snake
import generate_socials
import generate_stats
import generate_tech_stack


def main() -> None:
    parser = argparse.ArgumentParser(description="Regenerate all profile README SVG assets.")
    parser.add_argument("--offline", action="store_true", help="Skip live GitHub API calls.")
    parser.add_argument(
        "--dynamic-only",
        action="store_true",
        help="Only refresh API-backed stats, activity pulse, and contribution snake.",
    )
    args = parser.parse_args()

    if not args.dynamic_only:
        generate_hero.main()
        generate_identity.main()
        generate_tech_stack.main()
        generate_projects.main()
        generate_socials.main()

    # Refresh dynamic live-data SVGs
    old_argv = sys.argv
    try:
        sys.argv = [old_argv[0]] + (["--offline"] if args.offline else [])
        generate_stats.main()
        generate_snake.main()
    finally:
        sys.argv = old_argv

    print("All profile assets generated successfully.")


if __name__ == "__main__":
    main()
