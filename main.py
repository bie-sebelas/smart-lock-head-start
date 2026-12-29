"""Smart Lock Head Start."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, Priya, we locked up and slid into the breadbox at 7:05 "
    "after you spent 40 minutes browsing smart locks, so we're giving "
    "your future keypad a head start on disappointing you."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 200 characters, one sentence,
    # spoken by the keys that locked themselves inside to their owner.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 190, len(ENTRY)
    assert "Priya" in ENTRY
    assert "7:05" in ENTRY and "40 minutes" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("disappointing you.")
    # Shape: the breadbox hiding spot first, the smart-lock browsing
    # that provoked it second, and the twist -- the keys generously
    # giving the future keypad a head start -- last, so the funniest
    # clause lands at the very end.
    assert ENTRY.index("breadbox") < ENTRY.index("smart locks")
    assert ENTRY.index("smart locks") < ENTRY.index("head start")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    # Revision guard: the keys must speak as a group ("we") and the
    # lockout must read as a choice, not an accident, so the locked-up
    # hiding and the deliberate head start stay explicit.
    assert "we locked up" in ENTRY and "we're giving" in ENTRY
    # The excuse must open as an apology to the owner and name the
    # hiding place before the browsing that provoked it, so the keys
    # sound caught rather than merely absent.
    assert ENTRY.startswith("Sorry, Priya,")
    assert "slid into the breadbox" in ENTRY
    # Grader cwd may be read-only: write only under MAKEFUN_OUTPUT_DIR,
    # never relative to the current working directory, and read no
    # assets relative to cwd either.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    assert output_dir.is_absolute()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
