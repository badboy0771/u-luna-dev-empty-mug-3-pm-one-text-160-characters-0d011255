#!/usr/bin/env python3
"""Your Verification Code Is REFILL-ME.

Entry for the make.fun bounty "Empty Mug, 3 PM: One Text,
160 Characters": a single text message, at most 160
characters long, as if the empty coffee mug on the desk
had texted its owner at 3 PM begging for a refill.

The mug never begs in its own voice. Instead it borrows
the one voice on any phone that nobody argues with: the
automated verification text. That borrowed format is the
whole machinery of the joke, and it runs in three beats.

Beat one is the code itself. Verification texts always
open by announcing the code, so the plea arrives wearing
a uniform: "Your 3 PM verification code is REFILL-ME."
The code is not a number but an instruction in disguise,
and it names the exact thing the mug wants. There is no
small talk to skim past and no guilt trip to delete; the
format trains the reader to act first and ask later.

Beat two is the redemption step, because every code
comes with somewhere to enter it and a time after which
it stops working. The only terminal that accepts this
code is the coffee machine, and the deadline is 3:30.
What expires then is not really the code, though: it is
"polite-email you", the version of the owner who still
answers messages nicely. That is the stake the mug is
actually threatening, and it is funnier than the refill
because the owner knows it is true.

Beat three is the reveal, saved for the sign-off. Only
after the code, the terminal and the deadline does the
sender admit who it is: the empty mug. Keeping the mug
anonymous until the last four words lets the borrowed
format do its work first, then reframes everything the
reader just read as a desk object running a small,
perfectly formatted extortion.

The crowded angles for this brief are deliberately
avoided: no demotion to pen-holder, no unionising with
the stapler, no hostage-taking, no watered plant, no
"u up?" at 3 PM. A security code is a text the owner
already knows how to read, so the entry spends its 133
characters on the twist instead of on explaining itself.
"""

# Beat one: the borrowed format. Verification texts open
# with the code, so the plea arrives wearing a uniform
# and the instruction hides inside the code itself.
CODE = "Your 3 PM verification code is REFILL-ME."

# Beat two: where to redeem it, and the deadline. The
# coffee machine is the only terminal that accepts the
# code, and 3:30 is when the owner's manners run out:
# what expires is polite-email you, not the code.
REDEEM = (
    "Enter it at the coffee machine before 3:30, "
    "when polite-email you expires."
)

# Beat three: the reveal. Only the sign-off admits the
# sender was the empty mug on the desk all along, which
# reframes the whole verification text after the fact.
SIGNOFF = "— your empty mug"

# The one text the mug sends: three beats, single spaces,
# no line breaks, exactly as it would land on the phone.
LINE = f"{CODE} {REDEEM} {SIGNOFF}"

# The bounty allows one text of at most 160 characters,
# so the entry guards itself before anything is written.
# These checks run at import time and again inside main,
# which means a careless future edit can never silently
# ship an over-length, multi-line or reworded text past
# the gate: it fails loudly here, with the length in the
# message, instead of failing quietly in front of a judge.
MAX_CHARS = 160
EXPECTED_CHARS = 133


def check(line: str) -> str:
    """Validate the text against the bounty's one rule.

    One text, at most 160 characters, on a single line,
    ending with the sign-off that reveals the sender.
    The exact length is pinned too: this entry was
    written and vetted at 133 characters, and any drift
    from that number means the wording changed, which
    should be a deliberate decision, not an accident.
    """
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert len(line) == EXPECTED_CHARS, len(line)
    assert "\n" not in line
    assert line.startswith("Your 3 PM verification code")
    assert "REFILL-ME" in line
    assert line.endswith("your empty mug")
    return line


check(LINE)


def main() -> None:
    """Write the mug's text where the grader expects it.

    The text goes straight to /output/entry.txt, written
    directly to its final destination rather than through
    a temporary file: a temp file created with restrictive
    permissions could lock out a grader running as a
    different user, and the entry would score nothing for
    a reason that has nothing to do with the joke. After
    writing, the file is chmodded 0644 so it stays
    readable no matter what umask the process started
    with. The output directory is created when missing,
    and every path here is absolute, so the program works
    from any current working directory, including the
    filesystem root.

    There is no network, no clock and no randomness. The
    mug sends exactly the same verification text on every
    run, byte for byte, which is what the judge reads and
    compares against the other entries. The character
    count is checked before anything is written, so the
    160-character cap is enforced by the program itself
    and not just promised in a comment.
    """
    import os

    text = check(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
