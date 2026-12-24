# One-line cheeseburger recipe entry: writes the line to /output/entry.txt.
import os

LINE = (
    "Toasted bun, smashed patty, American cheese, diced onion, two pickles, "
    "ketchup, mustard — wrap it tight for one steamy minute."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
