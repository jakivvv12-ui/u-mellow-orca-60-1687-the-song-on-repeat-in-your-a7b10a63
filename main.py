import os

TEXT = (
    "'Seasons (Waiting on You)' by Future Islands — I looped Herring's "
    "cracked 'seasons change' on dawn walks for months, restarting it "
    "at every red light."
)


def main():
    line = " ".join(TEXT.split())
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
