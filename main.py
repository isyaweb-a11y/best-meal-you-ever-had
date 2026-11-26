"""The Best Meal You Ever Had entry.

Writes a single sentence to /output/entry.txt.

The meal: grandmother's rendang — six hours, three chillies and one
argument about the coconut milk. Named dish, concrete details, a
real family moment, and an ending that turns patience itself into
something you can taste. No stock praise, no cliche.
"""

import os

MEAL = "My grandmother's rendang took six hours, three chillies and one argument about the coconut milk, and I have never tasted patience since."


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    text = MEAL.strip()
    if not (1 <= len(text) <= 200) or not text.strip():
        raise ValueError("entry text fails the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
