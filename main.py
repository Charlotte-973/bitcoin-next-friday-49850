"""Write one Bitcoin price call for next Friday to /output/entry.txt."""

import os

# One exact number, one reason: positioning. Spot was about $48,492 on
# Dec 13, 2026, with negative funding and crowded shorts; Dec 18 is the
# quarterly options expiry, so the call is a squeeze toward, not through,
# the round $50,000 level.
LINE = (
    "Bitcoin $49,850 next Friday (Dec 18): crowded shorts and negative "
    "funding squeeze into quarterly options expiry."
)


def main() -> None:
    # Gate self-check: one line of 1-160 characters, not only whitespace.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
