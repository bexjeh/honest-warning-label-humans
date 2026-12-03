import os

LINE = "WARNING: Will spend 12 minutes in the self-checkout line to avoid talking to anyone, then flag down a cashier to fix it."


def verify_entry():
    assert 1 <= len(LINE.encode("utf-8")) <= 180, "entry must be 1-180 chars"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in LINE, "entry must be a single line"


def main():
    verify_entry()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
