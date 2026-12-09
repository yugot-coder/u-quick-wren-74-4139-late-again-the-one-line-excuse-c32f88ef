"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late -- one sentence,
under 140 characters -- to /output/entry.txt.

Stdlib only: no third-party imports, no network, no randomness.
The text is fixed, so every run writes byte-identical output.

Why this line works: the joke has two beats — first the absurd image
(a goat eating car keys), then the reversal, where the goat stares back
as if the human is the unreasonable one. The second beat is what lifts
it above a random animal excuse: the goat has an attitude, and the
speaker is suddenly on trial. Specific, fresh, and still something a
real person could say with a straight face.
"""

import os

EXCUSE = (
    "My neighbour's goat ate my car keys, "
    "then stared at me like I was the unreasonable one."
)


def main() -> None:
    # Gate: the entry must be 1 to 140 characters, not only whitespace.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
