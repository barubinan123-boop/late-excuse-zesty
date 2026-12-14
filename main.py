"""Write the funniest one-line late excuse to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Late Excuse"
(u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb).
Pure standard library; the gate wants UTF-8 text of 1-160 characters,
a single sentence.

Why this line: one scene, one emotion. Rosa's "just a sec" sets the
trap, 47 minutes is the extreme-but-believable number, and the
highlights land the twist on a named human -- she did not get held
up, she got her hair done. No second scene, no explanation after
the punchline, ends on the image.
"""

import os

# Final entry text: 98 bytes UTF-8, one sentence, inside the
# 1-160 character gate. Split across two literals only for line
# length; the joined string is the exact submitted line.
ENTRY = (
    "Sorry, Rosa asked me to hold her baby 'just a sec' "
    "and came back 47 minutes later with highlights."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def main() -> None:
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        # If /output cannot be created here, still try the write below
        # so the real error surfaces instead of a silent pass.
        pass
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
