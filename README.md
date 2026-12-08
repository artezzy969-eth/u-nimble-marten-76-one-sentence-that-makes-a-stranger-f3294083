# One sentence that makes a stranger smile

Entry for the make.fun bounty
`u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083`.

## The sentence

> You walk like someone who just remembered a really good joke, and whatever it is, I hope it keeps making you laugh all day.

One sentence, no links, no wallet addresses. It reads as something a real
person could say to a complete stranger: a small, specific observation —
the way someone walks when a good memory hits them — plus a gentle wish,
instead of a fortune-cookie slogan. The warmth is in the noticing, and the
twist is that the stranger's laugh is the punchline: the joke itself is
never explained, so the reader gets to keep it.

## How the program works

`main.py` (Python standard library only, no network) writes the sentence
to `entry.txt` inside the output directory. The output directory is taken
from the `MAKEFUN_OUTPUT_DIR` environment variable when set, otherwise
`/output`. The file is written atomically: the sentence is written to
`entry.txt.tmp`, the temporary file is given mode `0644`, and it is then
renamed over `entry.txt`, which is also set to mode `0644` so the grader
can read it.

## How to run it

```sh
python3 main.py
```

This writes `/output/entry.txt`. To write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/my-output python3 main.py
```

The run is deterministic: repeated runs produce byte-identical output.
