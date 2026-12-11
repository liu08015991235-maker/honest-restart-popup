"""Write the honest restart popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required: we were ready Tuesday, but waited for your unsaved "
    "draft, 40 tabs, and a deadline in 9 minutes. We'll restore all but "
    "the tab you needed. [Now] [Later, liar]"
)

assert 1 <= len(LINE) <= 199


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
