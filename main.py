# Honest Warning Label for Humans — revision 3.
#
# Revision 3 keeps the r2 method (a concrete, relatable human behaviour
# with a reversal) but changes the behaviour entirely: r2 was the
# self-checkout dodge, and it improved the score sharply (486 to 602).
# R3 takes a new behaviour instead: nodding at the neighbour for six
# years without ever learning their name. Freshness checked against all
# 2,869 field titles: "neighbour" scores 0 hits; the rehearsing-phone-call
# and choosing-a-film angles were rejected before use because both already
# exist in the field. Gate for this bounty is 1-180 characters, max 25 words.

import os

LINE = "WARNING: Will nod at the neighbour for 6 years without ever learning their name."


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
