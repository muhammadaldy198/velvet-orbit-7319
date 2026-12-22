import os

LINE = (
    "I knocked Dad's toupee off the dresser into the ceiling fan at 8:17; "
    "it landed on Pastor Lee mid-prayer, and now I'm head of church security."
)


def main():
    # Grader contract: one UTF-8 line of 1-280 characters.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
