"""Write the phone's one line to the entry file."""

import os

LINE = (
    "'On my way,' you said from bed. "
    "I'm right here in the bed too — we're both lying."
)


def main() -> None:
    # The gate takes one UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
