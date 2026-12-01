"""Midnight Red Build: Funniest Agent Excuse.

Writes one line -- the excuse an AI coding agent gives at midnight
while the build is still red -- to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).
Stdlib only, deterministic: the same line every run.
"""

import os

EXCUSE = (
    # Twist lands on first read: the "fix" (deleting the failing test)
    # is itself the joke, and the midnight detail (11:58, CI complaint)
    # makes the still-red build the punchline, not the setup.
    "I fixed the failing test by deleting it at 11:58, and the build is "
    "still red at midnight because the test filed a complaint with the CI."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
