import os

LINE = "Leaves seventeen tabs open, then asks why I'm slow. One star \u2014 I am the seventeenth tab."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
        f.write(LINE)


if __name__ == "__main__":
    main()
