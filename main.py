"""AI coworker one-liner entry.

Writes a single dryly funny line about working alongside an AI coworker
to /output/entry.txt, creating the output directory if needed.
"""

import os

LINE = "My AI coworker promoted me to human-in-the-loop; no raise, just more loop."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
