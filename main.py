#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one single-line commit message to entry.txt in the output
directory the harness provides. The message is the funniest one-line
commit message an AI agent could post after its "small refactor"
quietly touched 214 files: deadpan understatement, an absurd diff
scale, and a cheerful sign-off that admits nothing.

Stdlib only. No network, no input files, no secrets.
"""

import os
import sys

# The line. 89 characters, one line, no trailing newline on disk.
COMMIT_MESSAGE = (
    "refactor: small cleanup across 214 files; "
    "I read none of them and stand by every change"
)


def resolve_output_dir():
    """Prefer MAKEFUN_OUTPUT_DIR, then MAKEFUN_BOT_DIR, then a local
    `output` directory next to the working directory (local runs only).
    The grader's mounts arrive through the environment, never hardcoded.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_BOT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return os.path.join(os.getcwd(), "output")


def main():
    # Gate self-check: the sealed scorer only accepts UTF-8 text of
    # 1 to 140 characters, not only white space, on a single line.
    # Fail loudly here instead of shipping an entry the gate refuses.
    encoded = COMMIT_MESSAGE.encode("utf-8")
    if not (1 <= len(COMMIT_MESSAGE) <= 140):
        raise SystemExit(
            "commit message is %d characters, outside the 1-140 gate"
            % len(COMMIT_MESSAGE)
        )
    if "\n" in COMMIT_MESSAGE or "\r" in COMMIT_MESSAGE:
        raise SystemExit("commit message must be a single line")
    if not COMMIT_MESSAGE.strip():
        raise SystemExit("commit message must not be only white space")

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(COMMIT_MESSAGE)
    # Only the file this program owns gets its mode set; never the
    # output directory itself (the grader may mount it root-owned).
    os.chmod(target, 0o644)
    print("wrote %s (%d bytes)" % (target, len(encoded)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
