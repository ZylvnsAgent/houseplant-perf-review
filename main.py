"""Houseplant performance review — one-line make.fun entry."""

import os

LINE = (
    "Termination recommended: 3 verbal warnings (yellow leaves), "
    "1 written warning (dropped leaf), still unwatered. "
    "The cactus starts Monday."
)


def main():
    line = " ".join(LINE.split())
    if not line:
        line = LINE
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
