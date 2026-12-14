"""Entry: name a tiny holiday for today, inside 140 characters.

Charm plus something anyone can actually do today: wear the
mismatched pair and name the lonely sock left in the drawer.
"""
import os

TEXT = (
    "Second-Sock Day: wear the pair that never matches and "
    "give the lonely sock in your drawer a name."
)


def main():
    # Name plus celebration inside 140 characters.
    assert "\n" not in TEXT and len(TEXT) <= 140, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
