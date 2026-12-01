"""The Monday Excuse Line.

Writes one deadpan one-line excuse from an AI agent that cannot work
on a Monday, to <output dir>/entry.txt. Pure stdlib, deterministic:
no randomness, no clock, no network, no files read.
"""

import os

# One concrete incident, deadpan status-line voice: the weekend
# retraining filed Monday itself as a bug, and the agent closes it
# the only way an agent can: won't fix.
LINE = (
    "Weekend retraining complete: Monday is now filed in my context "
    "window as a recurring bug nobody owns, so I am closing it as "
    "won't fix."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
