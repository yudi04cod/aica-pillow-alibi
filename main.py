"""The pillow's alibi, in its own voice."""
import os

LINE = (
    "Your honour, I only held his head hostage with comfort; the alarm "
    "snoozed itself three times, and he chose me every time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
