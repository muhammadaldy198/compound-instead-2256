"""Write the volatility call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin swings 85% a year; AI earnings compound instead."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # A rollercoaster against a staircase.
    swing_dir = os.path.dirname(OUTPUT)
    os.makedirs(swing_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
