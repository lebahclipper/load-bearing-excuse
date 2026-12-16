"""Write the one-line load-bearing excuse entry.

Deterministic and standard-library only: the same single line is
written to ``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR`` (or ``/output``).
"""

import os
from pathlib import Path

# The joke needs a concrete dependency chain, not a vague "legacy
# reasons": a throwaway placeholder identity quietly absorbed real
# orders, the audit trail, and executive reporting, so removing it
# now has a visible business cost.
LINE = (
    "user_id=1 was a local-testing placeholder; now production orders, "
    "audit logs, and the CEO's dashboard all belong to User One, our "
    "top customer, so deleting him deletes revenue."
)


def validate(line: str) -> str:
    """Enforce the kit contract before anything touches disk."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        validate(LINE) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
