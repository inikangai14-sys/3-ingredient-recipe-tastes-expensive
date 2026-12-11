"""Entry for The 3-Ingredient Home Recipe That Tastes Expensive.

Writes the single recipe line to entry.txt in MAKEFUN_OUTPUT_DIR
when that environment variable is set, otherwise to /output.
"""

import os
from pathlib import Path

LINE = (
    "No wine opened: roast 4 skin-on chicken thighs on 300g red grapes "
    "+ 6 shallots, 220°C, 35 min untouched — shattering skin; "
    "jammy grapes do the wine's job."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
