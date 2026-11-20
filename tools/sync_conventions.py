#!/usr/bin/env python3
"""Copy the shared-conventions block from CONVENTIONS.md into every skill.

Each skill must be installable alone, so the conventions live inside each
SKILL.md. This script keeps those copies identical to the single source of
truth. Run it after editing CONVENTIONS.md:

    python tools/sync_conventions.py          # rewrite the blocks
    python tools/sync_conventions.py --check  # exit 1 if any skill is out of sync
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BLOCK = re.compile(r"<!-- BEGIN shared-conventions -->.*?<!-- END shared-conventions -->",
                   re.S)


def source_block() -> str:
    m = BLOCK.search((ROOT / "CONVENTIONS.md").read_text(encoding="utf-8"))
    if not m:
        sys.exit("CONVENTIONS.md has no shared-conventions block")
    return m.group(0)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    block = source_block()
    stale = []
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        text = skill.read_text(encoding="utf-8")
        if not BLOCK.search(text):
            stale.append(f"{skill.parent.name}: no shared-conventions block")
            continue
        new = BLOCK.sub(lambda _: block, text)
        if new != text:
            stale.append(skill.parent.name)
            if not args.check:
                skill.write_text(new, encoding="utf-8")
    if args.check and stale:
        print("Out of sync: " + ", ".join(stale))
        return 1
    print("Synced: " + (", ".join(stale) if stale else "nothing to do"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
