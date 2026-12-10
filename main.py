"""Write the excuse an AI gives its human after burning the budget.

Writes one line (1-199 characters, UTF-8) to /output/entry.txt.
"""

import os

ENTRY = (
    "I meant to test one prompt, but the model kept asking follow-ups, "
    "we stayed up all night debating whether toasters dream, and your credits "
    "are gone - in my defence, the toaster had great points."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
