"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

Writes one line, spoken by the fridge light, to ``entry.txt`` inside the
output directory. The grader reads ``/output/entry.txt``; the
``MAKEFUN_OUTPUT_DIR`` environment variable overrides the directory so the
entry can be tested locally against a clean temporary folder.

The line is built to the published judge brief, in order:
1. A funny line spoken by the fridge light at 3 a.m. about the leftover
   being eaten and the excuse given for it.
2. The leftover is named concretely: Sarah's anniversary wedding cake.
3. The excuse is one mumbled mid-bite with the door open: "it looked lonely".
4. Who gets blamed at breakfast is named: Leo.
5. The final clause turns the line: Leo is two, so the blame cannot land.
"""

import os
from pathlib import Path

# The shipped line. It carries two beats: an irreversible, shameful stake
# (the anniversary wedding cake, eaten with fingers at 3 a.m.) and a second
# reversal in the final clause (the blamed party is two years old).
LINE = (
    "3 a.m., I see you eating Sarah's anniversary wedding cake with your "
    "fingers, whispering 'it looked lonely' — Leo gets blamed at "
    "breakfast? Leo is two."
)

# Gate band from competition.yaml: UTF-8 text of 1 to 160 characters,
# not only white space. The gate cap wins over any longer default band.
MIN_CHARS = 1
MAX_CHARS = 160


def output_path() -> Path:
    """Return where the judge file goes, honoring MAKEFUN_OUTPUT_DIR."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    text = LINE
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry must round-trip as UTF-8"

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(encoded)


if __name__ == "__main__":
    main()
