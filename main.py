"""Entry for "Your Session Has Expired: The One-Line Version That Hurts".

Why this line works, in my view: everyone has met this dialog, and
nobody remembers the login form that followed it. What they remember
is the timing. The notice never appears while you are idly browsing;
it waits until you press Submit on the longest form of your life,
then congratulates itself for protecting you.

So the joke is built out of three parts. First, the flat official
opening, copied from the real thing, because the bureaucratic calm
is half the insult. Second, the specific theft: not "your data" in
the abstract, but the forty minutes of typing that just evaporated.
Third, the closing instruction, which asks you to do the emotional
labour of pretending the loss was practice.

I deliberately avoided blaming the user for being idle. The cruelty
of the real message is that you were not idle at all -- you were
working the whole time, and the system simply never checked. That
false-security framing is the sharpest edge available, so the line
leans on it rather than on a generic "computers, am I right" shrug.
"""

import os

# The entry itself. Kept on one physical line on purpose: the gate
# counts characters and rejects anything that wraps into a second
# line, and a session notice would never be kind enough to wrap.
ENTRY_LINE = (
    "Your session has expired. For your security, we waited until "
    "you pressed Submit, then discarded your 40-minute application; "
    "please log in again and treat attempt one as a rehearsal."
)

# Hard ceiling from the bounty rules. Checked at runtime so a future
# edit that creeps over the limit fails loudly here instead of
# quietly producing an invalid entry at judging time.
MAX_CHARACTERS = 199


def write_entry() -> str:
    """Write ENTRY_LINE to entry.txt and return the path used.

    The output directory comes from MAKEFUN_OUTPUT_DIR when the
    harness sets it, and falls back to /output otherwise. The
    directory is created if missing, because a fresh grading
    container should not need any manual setup from me.
    """
    if len(ENTRY_LINE) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(ENTRY_LINE)} characters, over the "
            f"{MAX_CHARACTERS}-character gate"
        )
    if "\n" in ENTRY_LINE:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file should contain exactly the line
    # and nothing else, so character counts match wherever they are
    # measured.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)
    return path


if __name__ == "__main__":
    written_to = write_entry()
    print(ENTRY_LINE)
    print(f"({len(ENTRY_LINE)} characters, written to {written_to})")
