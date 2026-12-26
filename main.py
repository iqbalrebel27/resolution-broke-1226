"""Four Words for Grandma — one funny line, max 160 chars."""
import os

LINE = (
    "resolution: stop swearing. 12:01am jan 1, i stubbed my toe on the "
    "confetti cannon and my nephew is proudly repeating all four words to grandma."
)


def main():
    assert "\n" not in LINE and len(LINE) <= 160
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
