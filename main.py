"""Write one sentence that makes a stranger smile to /output/entry.txt.

Stdlib only, no network. The output directory is taken from the
MAKEFUN_OUTPUT_DIR environment variable when set, otherwise /output.
The entry is written atomically (temporary file + rename) and the
resulting file is made readable (mode 0644) so the grader can read it.
"""

import os

SENTENCE = (
    "You walk like someone who just remembered a really good joke, "
    "and whatever it is, I hope it keeps making you laugh all day."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
