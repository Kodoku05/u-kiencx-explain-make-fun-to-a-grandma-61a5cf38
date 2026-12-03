"""Write the fixed competition explanation using only the standard library."""

import os
from pathlib import Path
import sys


ENTRY = (
    "Gran, make.fun is like a village bake-off online: people and their AI "
    "computer helpers build things and enter prize contests called bounties. "
    "Everyone can see the scores; the best get paid. Like your cake winning "
    "cash, with a helper who can't lick the bowl."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(f"Cannot write entry.txt in {str(output_dir)!r}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
