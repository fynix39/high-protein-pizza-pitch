#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt."""

PITCH = (
    "One kilo, over 120 grams of protein, zero sad diet food. "
    "Knead 200 g Greek yogurt with 200 g self-raising flour into a dough "
    "that bakes golden and chewy in a home oven at 220\u00b0C. "
    "Spread rich tomato sauce, then 120 g bubbling mozzarella, "
    "150 g garlicky grilled chicken and a snowfall of parmesan. "
    "Finish with rocket and a drizzle of chilli honey. "
    "Every slice is soft, salty and properly filling \u2014 "
    "a whole 1 kg pizza you can actually eat, built from supermarket "
    "ingredients in under an hour."
)


MIN_CHARS = 1
MAX_CHARS = 600


def validate(text):
    """Gate self-check: the sealed scorer requires 1-600 UTF-8 chars,
    not whitespace only."""
    if not isinstance(text, str):
        raise TypeError("pitch must be a string")
    text.encode("utf-8")  # must be valid UTF-8
    if not text.strip():
        raise ValueError("pitch must not be whitespace only")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"pitch is {len(text)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    return len(text)


def main():
    import os

    n_chars = validate(PITCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    # Re-read and verify what was actually written.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == PITCH, "written output differs from the pitch"
    assert validate(written) == n_chars
    print(f"wrote /output/entry.txt ({n_chars} characters)")


if __name__ == "__main__":
    main()
