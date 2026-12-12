"""Phone Dies at 1%: One-Line Joke Contest (make.fun, program/v1).

Prints one funny line about the moment a phone dies at 1% battery and
writes it to /output/entry.txt for the make.fun program/v1 harness.
"""

import os

LINE = "At 1%, my phone doesn't die — it performs a dramatic farewell tour: one last photo, one unsent text, then black screen like it owed me money."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

# Entry for make.fun: Phone Dies at 1%
