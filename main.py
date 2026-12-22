"""Write the forecasting call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: AI "
    "forecasts beat Europe's best on 97% of targets; Bitcoin "
    "predicts nothing."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # Tomorrow modeled on one side, silence on the other.
    sky_dir = os.path.dirname(OUTPUT)
    os.makedirs(sky_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
