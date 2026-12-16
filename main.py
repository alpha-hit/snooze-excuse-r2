"""Round 2 polish entry: funniest one-line excuse for hitting snooze.

Brief: exactly one line, max 120 characters, written to entry.txt in the
output directory. Judged pairwise: funniest, most human, most original.

Round 1 angle ("Unanimous at 6:47") ranked mid-field, so this round moves
to new territory: the alarm as contract negotiator, exact clock times,
and a final-clause reversal in the last few words.

Candidate variants drafted fresh this session:
1. "I took my alarm's final offer—nine minutes, no extensions—then spent
   minute eight hiring a second alarm as my lawyer." (117 chars)
   Rejected: funny, but near the limit and the lawyer reveal arrives
   with less snap; "minute eight" is vaguer than a clock time.
2. "At 6:30 I signed for nine minutes, no extensions; at 6:38 my lawyer
   (a second alarm) found the loophole." (104 chars)
   Chosen: two exact times bookend the deal, the contract language is
   deadpan, and the parenthetical lawyer plus "loophole" lands the
   reversal in the final clause.
3. "Clause 9 gave me nine minutes if I rose at 6:39; clause 10, in
   smaller print, let 6:39-me fire the negotiator." (110 chars)
   Rejected: clever paperwork, but "fire the negotiator" is a weaker,
   less human punchline than hiring counsel against your own alarm.
"""

import os

ENTRY = (
    "At 6:30 I signed for nine minutes, no extensions; at 6:38 my "
    "lawyer (a second alarm) found the loophole."
)


def main() -> None:
    assert ENTRY and "\n" not in ENTRY, "entry must be exactly one line"
    assert len(ENTRY) <= 120, "entry must fit the 120-character gate"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
