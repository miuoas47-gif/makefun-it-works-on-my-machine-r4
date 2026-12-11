#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse -- make.fun entry, round 4.

Writes one specific-confession excuse line to entry.txt in the output
directory. Deterministic: a fixed constant, no clock, no randomness,
no network, no arguments, exits 0.

Why round 4: round 3 failed run_completes because it wrote entry.txt
through a private tempfile (mode 0600) and then renamed it into
/output. The grader reads outputs as another user, so a 0600 file was
unreadable to it. The fix here: write entry.txt DIRECTLY with open()
at its final path -- no tempfile, no rename -- then chmod the file
0644 and the output directory 0755 before exiting.
"""
import os

LINE = ("It works on my machine because my laptop still runs the 2 a.m. "
        "hotfix branch Jenkins never built, and Priya watched it crash "
        "at 09:04.")


def main():
    # Enforce the sealed scorer's rule ourselves: entry.txt must be UTF-8
    # text of 1-200 characters, not only whitespace, and a single line.
    # Fail loudly here rather than write a file the scorer rejects.
    if not (1 <= len(LINE) <= 200):
        raise ValueError(f"excuse line is {len(LINE)} chars, must be 1-200")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("excuse line must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write at the final path: no tempfile, no rename (round 3 fix).
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        # In the grader /output is a root-owned mount the program cannot
        # chmod; the 0644 file mode above is what the grader needs to read
        # the output. Never let this fail the run.
        pass


if __name__ == "__main__":
    main()
