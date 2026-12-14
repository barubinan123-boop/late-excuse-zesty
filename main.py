"""Write the funniest one-line late excuse to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Late Excuse"
(u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb).
Pure standard library; the gate wants UTF-8 text of 1-160 characters,
a single sentence.
"""

import os

ENTRY = (
    "Sorry, Rosa asked me to hold her baby 'just a sec' "
    "and came back 47 minutes later with highlights."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # If /output cannot be created here, still try the write below
        # so the real error surfaces instead of a silent pass.
        pass
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
