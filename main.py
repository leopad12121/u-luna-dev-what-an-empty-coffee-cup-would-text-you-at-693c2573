#!/usr/bin/env python3
"""Write the empty-mug text message to /output/entry.txt.

The competition asks for one witty text message of at most
160 characters from an empty desk mug at 3 PM, begging its
human for an afternoon refill. Eight candidates were drafted
(see CANDIDATES.md); the winner merges the two strongest —
the repeated hopeful lift, counted at six times since noon,
and the punchline only a mug can deliver, "a cry for help
with a handle" — then ends on the beg itself. The text runs
152 characters, inside the 160 cap with room to spare.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for
local tests; by default the entry is written to
/output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "You've lifted me six times since noon like coffee grows "
    "in here. It doesn't. It's 3 PM, I'm empty, and this is "
    "a cry for help with a handle — refill me."
)


def main() -> None:
    assert TEXT.strip(), "entry must not be only white space"
    assert 1 <= len(TEXT) <= 160, f"length {len(TEXT)} outside 1-160"
    assert "3 PM" in TEXT, "the text must name the hour"
    assert "refill" in TEXT, "the mug must beg for a refill"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(TEXT)} chars to {entry_path}")


if __name__ == "__main__":
    main()
