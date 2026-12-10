#!/usr/bin/env python3
"""Install mots (Mirror of the Self) as a linked Antigravity user skill."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


SKILL_NAME = "mots"
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL = SCRIPT_DIR.parent


def expanded(value: str) -> Path:
    return Path(value).expanduser().absolute()


def link_state(link: Path) -> str:
    if link.is_symlink():
        if not link.exists():
            return "dangling"
        if link.resolve() == SKILL:
            return "linked"
        return "conflict"
    if link.exists():
        return "conflict"
    return "absent"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command", nargs="?", choices=("install", "status", "uninstall"), default="install"
    )
    parser.add_argument(
        "--agents-skills-dir",
        default="~/.agents/skills",
        help="User-global Agent Skills directory discovered by Antigravity (default: ~/.agents/skills)",
    )
    parser.add_argument(
        "--gemini-skills-dir",
        default=None,
        help="Optional legacy/explicit Antigravity global skills directory (e.g. ~/.gemini/config/skills)",
    )
    args = parser.parse_args(argv)

    if args.command == "install" and not (SKILL / "SKILL.md").is_file():
        raise ValueError(f"Missing skill entrypoint: {SKILL / 'SKILL.md'}")

    targets: list[tuple[str, Path]] = [("agy", expanded(args.agents_skills_dir) / SKILL_NAME)]
    if args.gemini_skills_dir:
        targets.append(("gemini", expanded(args.gemini_skills_dir) / SKILL_NAME))

    # Validate all targets before making any filesystem changes.
    planned: list[tuple[str, Path, str]] = []
    for label, link in targets:
        state = link_state(link)
        if state == "conflict" and args.command != "status":
            raise ValueError(f"Refusing to replace or remove {link}: it is not a link to {SKILL}")
        if state == "dangling" and args.command == "install":
            raise ValueError(f"Dangling skill symlink exists at {link}; remove or uninstall it first")
        planned.append((label, link, state))

    for label, link, state in planned:
        if args.command == "status":
            print(f"{label:8} {state}: {link}")
            continue
        if args.command == "install":
            if state == "absent":
                link.parent.mkdir(parents=True, exist_ok=True)
                link.symlink_to(SKILL, target_is_directory=True)
                print(f"linked   {link} -> {SKILL}")
            else:
                print(f"ok       already linked: {link}")
        elif args.command == "uninstall":
            if state in ("linked", "dangling"):
                link.unlink()
                print(f"removed  {link}")
            else:
                print(f"ok       no skill link: {link}")

    if args.command == "install":
        print(f"done     Start a new Antigravity session if {SKILL_NAME} is not yet listed.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        print(f"error    {error}", file=sys.stderr)
        sys.exit(1)
