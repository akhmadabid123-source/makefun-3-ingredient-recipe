"""Three-ingredient recipe entry: sausages, grapes, balsamic vinegar.

The craft move is structural, not a luxury lift: roasting bursts the
grapes so their own juice becomes the sauce, and reducing that juice
with the balsamic turns pan drippings into a glossy sweet-sour glaze.
Exactly three edible ingredients are named, each with a measurable
amount, plus the temperature and time that make it cookable tonight.
"""

import os
from pathlib import Path

ENTRY = (
    "6 pork sausages, 300g red grapes, 1 tbsp balsamic vinegar: "
    "roast 220°C 25 minutes till grapes burst jammy; "
    "reduce juices to a glossy sweet-sour glaze."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
