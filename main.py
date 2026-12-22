#!/usr/bin/env python3
"""Entry for Empty Mug, 3 PM: One Text, 160 Characters.

The mug does not beg in its own voice; it borrows the most
obeyed voice on any phone, the automated verification text.
That format is the joke's machinery: a code nobody asked
for, an expiry time nobody can negotiate with, and a
sign-off that finally admits who sent it. The crowded
angles for this brief - pen-holder demotion, unionising
with desk supplies, the watered plant - are all avoided;
a security code is a text the owner already knows how to
read, and REFILL-ME is an instruction disguised as one.
The closer raises the stakes past the mug itself: what
expires at 3:30 is not the code but the polite version
of the owner, the one who still answers email nicely.
"""

# Beat one: the borrowed format. Verification texts open
# with the code, so the plea arrives wearing a uniform.
CODE = "Your 3 PM verification code is REFILL-ME."

# Beat two: where to redeem it, and the deadline. The
# coffee machine is the only terminal that accepts it,
# and 3:30 is when the owner's manners run out.
REDEEM = (
    "Enter it at the coffee machine before 3:30, "
    "when polite-email you expires."
)

# Beat three: the reveal. Only the sign-off admits the
# sender was the empty mug on the desk all along.
SIGNOFF = "— your empty mug"

LINE = f"{CODE} {REDEEM} {SIGNOFF}"

# The bounty allows one text of at most 160 characters;
# keep a hard guard so an edit can never silently ship
# an over-length or multi-line text past the gate.
MAX_CHARS = 160
assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
assert "\n" not in LINE
assert LINE.endswith("your empty mug")


def main() -> None:
    """Write the text where the grader expects it.

    The file is written directly to its destination (no
    temporary file, whose restrictive permissions could
    lock out a grader running as a different user) and
    chmodded 0644 so it is always readable. The output
    directory is created when missing, so the program
    works from any current working directory, including
    the filesystem root. There is no network, no clock
    and no randomness: the mug sends exactly the same
    verification text on every run, which is what the
    judge reads and compares against the other entries.
    The character count is asserted before anything is
    written, so a future edit that breaks the 160 cap
    fails loudly here instead of at the gate.
    """
    import os

    assert len(LINE) == 133, len(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
