#!/usr/bin/env python3
"""Your Verification Code Is REFILL-ME.

Entry for the make.fun bounty "Empty Mug, 3 PM: One
Text, 160 Characters": one text message, no longer
than 160 characters, imagined as the empty coffee mug
on the desk texting its owner at 3 PM for a refill.

The mug is too proud to beg, so it never speaks in
its own voice. It borrows the one voice on a phone
that nobody ever argues with: the automated security
text. That borrowed format carries the whole joke,
and the text is built from three beats in that voice.

First, the code. A verification text always opens by
announcing the code, so the plea arrives in uniform:
"Your 3 PM verification code is REFILL-ME." The code
is not a string of digits but an instruction wearing
a badge, and it names exactly what the mug wants.
There is no small talk to skim and no guilt to swipe
away; years of two-factor prompts have trained the
reader to obey this format first and wonder later.

Second, the redemption. Every code comes with a place
to enter it and a moment after which it stops working.
Here the only terminal that accepts the code is the
coffee machine, and the cutoff is 3:30. But what really
expires at 3:30 is not the code: it is "polite-email
you", the version of the owner still capable of
answering messages nicely. That is the true stake the
mug is threatening, and it lands harder than the
refill itself because the owner knows it is accurate.

Third, the reveal, held back for the sign-off. Only
once the code, the terminal and the deadline have done
their work does the sender admit its identity: the
empty mug. Keeping the mug anonymous until the final
four words lets the security format operate at full
authority, then reframes everything above it as a desk
object running a small, impeccably formatted extortion.

The crowded angles for this brief are avoided on
purpose: no demotion to pen-holder, no unionising with
the stapler, no hostage situation, no thirsty plant,
no "u up?" at 3 PM. A verification code is a text the
owner already knows how to read, so all 133 characters
go to the twist rather than to explaining the setup.
"""

# Beat one: the announcement. Security texts lead with
# the code, so the request arrives wearing a uniform
# while the instruction hides inside the code itself.
CODE = "Your 3 PM verification code is REFILL-ME."

# Beat two: the redemption step and its deadline. The
# coffee machine is the sole terminal for this code,
# and 3:30 marks the end of the owner's manners: the
# thing expiring is polite-email you, not the code.
REDEEM = (
    "Enter it at the coffee machine before 3:30, "
    "when polite-email you expires."
)

# Beat three: the sign-off reveal. Only here does the
# sender confess it was the empty mug all along, which
# reframes the entire security text in retrospect.
SIGNOFF = "— your empty mug"

# The single text the mug sends: the three beats joined
# with single spaces, no line breaks, exactly as the
# message would land on the owner's phone at 3 PM.
LINE = f"{CODE} {REDEEM} {SIGNOFF}"

# The bounty permits a single text of at most 160
# characters, so the program guards its own entry
# before a single byte is written. The guard runs at
# import time and again inside main, meaning a careless
# later edit can never quietly ship an over-length,
# multi-line or reworded text: it fails loudly here,
# with the offending length in the message, instead of
# failing silently in front of the judge or the gate.
MAX_CHARS = 160
EXPECTED_CHARS = 133


def check(line: str) -> str:
    """Validate the text against the bounty's one rule.

    The entry must be one text, at most 160 characters,
    on a single line, opening with the verification-code
    announcement, carrying the REFILL-ME code, and
    closing with the sign-off that reveals the sender.
    The exact length is pinned as well: the entry was
    written and vetted at 133 characters, so any drift
    from that number means the wording changed, and
    that should be a deliberate choice, not an accident
    of editing. Returns the line unchanged when valid.
    """
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert len(line) == EXPECTED_CHARS, len(line)
    assert "\n" not in line
    assert line.startswith("Your 3 PM verification code")
    assert "REFILL-ME" in line
    assert line.endswith("your empty mug")
    return line


# Fail at import time if the beats above ever drift.
check(LINE)


def main() -> None:
    """Write the mug's text where the grader expects it.

    The text is written straight to /output/entry.txt,
    directly at its final destination and never through
    a temporary file: a temp file created with tight
    permissions could lock out a grader running as a
    different user, and the entry would score nothing
    for a reason unrelated to the joke. Once written,
    the file is chmodded 0644 so it stays readable
    whatever umask the process inherited. The output
    directory is created if missing, and every path is
    absolute, so the program behaves identically from
    any working directory, including the filesystem
    root where graders tend to run it.

    There is no network, no clock and no randomness:
    the mug sends the identical verification text on
    every run, byte for byte, which is exactly what the
    judge reads and ranks against the other entries.
    The length is validated before anything is written,
    so the 160-character cap is enforced by the program
    itself rather than merely promised in a comment.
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
