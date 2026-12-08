"""One-Line Memecoin Pitch entry.

Invented memecoin name + one sentence pitching it with a straight face.
Writes the pitch to /output/entry.txt. Pure standard library, deterministic.
"""

import os

ENTRY = "RentDue: the coin that arrives on the first, leaves on the second, and guarantees you will feel it every month."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
