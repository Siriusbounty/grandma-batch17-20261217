"""Explain a modern job to grandma in one sentence, at most 25 words.

Specifics: the job is sorting spam and scam messages before they
reach people — no jargon like 'filter', 'phishing', or 'moderation'.
The analogy grandma already understands is a stranger at the door
pretending to be her grandson who urgently needs money: impersonation
plus urgency, which is exactly how the scam works, mapped onto her
computer inbox. The sentence stays within the 25-word limit and is
addressed directly to her ('Grandma, I sort...'). Output contract:
SENTENCE is written verbatim to entry.txt (/output/entry.txt when
/output exists, else entry.txt), then printed with its character and
word counts; entry text unchanged by this docstring revision.
"""

import os

SENTENCE = (
    "Grandma, I sort messages on your computer, binning the ones from "
    "strangers pretending to be your grandson who urgently needs money."
)


def main() -> None:
    target = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)
    print(f"({len(SENTENCE)} characters, {len(SENTENCE.split())} words)")


if __name__ == "__main__":
    main()
