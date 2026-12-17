"""The Pillow's Alibi: not guilty, merely the venue."""

LINE = (
    "I didn't keep you asleep; I hosted negotiations between you "
    "and five alarms, and you surrendered on my premises."
)


def main() -> None:
    import os

    assert len(LINE) <= 160, "one crisp alibi, no second joke"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
