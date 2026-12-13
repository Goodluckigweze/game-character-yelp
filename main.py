import os

# The rating is the joke: 5 stars from a character with only 3 lives.
LINE = (
    "5 stars, which is 2 more lives than I have: Leo spent all 3 of mine "
    "walking me into the same spike pit, said sorry to the screen, and "
    "I would queue up again."
)


def main():
    assert len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
