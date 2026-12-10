#!/usr/bin/env python3
"""Create visually blinded copies of two candidate images for cold MotS judging."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import secrets
import shutil
import sys


def blind_pair(
    round_num: int,
    out_dir: Path,
    incumbent: Path,
    challenger: Path,
    slot_order: str = "random",
) -> dict[str, object]:
    """Copy two images to neutral slot names (rN_img1, rN_img2) without metadata clues."""
    if round_num < 1:
        raise ValueError(f"--round must be >= 1, got {round_num}")

    inc = incumbent.expanduser().resolve()
    chal = challenger.expanduser().resolve()
    if not inc.is_file():
        raise FileNotFoundError(f"Incumbent image not found: {incumbent}")
    if not chal.is_file():
        raise FileNotFoundError(f"Challenger image not found: {challenger}")
    if inc == chal:
        raise ValueError("Incumbent and challenger must be two distinct files")

    out = out_dir.expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)

    if slot_order == "incumbent-first":
        pairs = [("incumbent", inc), ("challenger", chal)]
    elif slot_order == "challenger-first":
        pairs = [("challenger", chal), ("incumbent", inc)]
    elif slot_order == "alternate":
        if round_num % 2 == 1:
            pairs = [("challenger", chal), ("incumbent", inc)]
        else:
            pairs = [("incumbent", inc), ("challenger", chal)]
    elif slot_order == "random":
        if secrets.randbelow(2) == 0:
            pairs = [("incumbent", inc), ("challenger", chal)]
        else:
            pairs = [("challenger", chal), ("incumbent", inc)]
    else:
        raise ValueError(f"Unsupported slot order: {slot_order}")

    slot_to_path: dict[str, str] = {}
    slot_to_role: dict[str, str] = {}
    slot_to_source: dict[str, str] = {}

    for idx, (role, src) in enumerate(pairs, start=1):
        ext = src.suffix.lower() or ".img"
        dest = out / f"r{round_num}_img{idx}{ext}"
        shutil.copyfile(src, dest)
        slot_name = f"Image {idx}"
        slot_to_path[slot_name] = str(dest)
        slot_to_role[slot_name] = role
        slot_to_source[slot_name] = str(src)

    manifest = {
        "round": round_num,
        "slot_order_mode": slot_order,
        "blinded_paths": slot_to_path,
        "slot_to_role": slot_to_role,
        "slot_to_source": slot_to_source,
    }
    manifest_path = out / f"r{round_num}_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    manifest["manifest_path"] = str(manifest_path)
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--round", type=int, required=True, help="1-based round number")
    parser.add_argument(
        "--out-dir",
        type=Path,
        required=True,
        help="Scratch directory for blinded copies and private round manifest",
    )
    parser.add_argument("--incumbent", type=Path, required=True, help="Current surviving winner")
    parser.add_argument("--challenger", type=Path, required=True, help="Fresh candidate image")
    parser.add_argument(
        "--order",
        choices=("random", "alternate", "incumbent-first", "challenger-first"),
        default="random",
        help="Slot assignment strategy (default: random)",
    )
    args = parser.parse_args(argv)

    manifest = blind_pair(
        round_num=args.round,
        out_dir=args.out_dir,
        incumbent=args.incumbent,
        challenger=args.challenger,
        slot_order=args.order,
    )
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
