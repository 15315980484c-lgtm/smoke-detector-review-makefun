"""Write a smoke detector's one-line restaurant review."""

import os

LINE = "★☆☆☆☆ From my ceiling seat, the chef served charcoal chicken while everyone waved a tea towel at me; I screamed through the course — the smoke had more flavor."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
