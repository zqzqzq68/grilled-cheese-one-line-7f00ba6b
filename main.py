"""One-line recipe for the perfect grilled cheese sandwich.

Writes the single sentence that is this entry's whole output to
/output/entry.txt (falling back to ./output/entry.txt when /output
is not available, e.g. a local run).
"""

import os

LINE = (
    "Mayo edge-to-edge on two 1/2-inch sourdough slices; "
    "pile 60g grated sharp cheddar and Gruyère to the rims for lacy edges; "
    "cook covered on low, 3 min per side, till deep gold; "
    "rest 1 min, then cut."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
