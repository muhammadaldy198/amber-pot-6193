"""Write the one-line ramen recipe to /output/entry.txt."""

import os

LINE = (
    "Steam clams 8 min in sake, ginger and kombu water, whisk 1 tsp shio "
    "tare and yuzu zest into 350ml hot liquor, add 90-sec alkaline noodles, "
    "clams, wakame, scallions, nori: clams season their own broth."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
