"""Phone at 1%: The Funniest Excuse.

Writes one deterministic English one-liner (<=140 chars) in the
dying phone's own voice to /output/entry.txt.
"""

from pathlib import Path

# Chosen after screening eight distinct candidates for a final-beat
# reversal, a specific mechanism, and tightness, then comparing the
# two finalists head-to-head in both orders. This line won: the
# would-be rescue (flashlight on at 1% to find the charger) is
# itself the cause of death, and the last beat reverses "rescue"
# into "killed the patient".
LINE = (
    "You turned on my flashlight at 1% to find my charger. "
    "Congratulations \u2014 the rescue killed the patient."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
