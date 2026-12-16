import os

LINE = (
    "i sat on your face at 3:04 to check you weren't dead. "
    "you're not. you're welcome. heroes get fed first."
)


def main():
    # Exactly one line, well under the 120-character gate.
    assert "\n" not in LINE and len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
