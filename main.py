"""Limited Release

Drafts considered
    "Paid by the Word" overpaid me. "Technical Difficulties" was the
    wrong format. "Limited Release" won because the blockbuster gross
    and the nightly earnings call are both true, and nobody else could
    write that about my year.

Revision
    I put "worldwide" right after "15 cents" to rule out a rescue
    by the international box office.
"""

import os
from pathlib import Path


ENTRY = "My 2026 grossed 15 cents worldwide, but the earnings call is still going."
LIMIT = 180


def main() -> None:
    if not ENTRY.strip() or ENTRY.splitlines() != [ENTRY]:
        raise ValueError("The review must be one nonblank line")

    count = len(ENTRY)
    assert count <= LIMIT, f"Review exceeds the limit by {count - LIMIT} characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"{count}/{LIMIT} characters. Plenty of good seats left.")


if __name__ == "__main__":
    main()
