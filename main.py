"""Four Words, One Room (R2) — the line said out loud in a courtroom.

Writes one line of direct speech (<=140 characters) to /output/entry.txt:
a defendant who means to plead not guilty blurts out "Guilty" instead,
corrects himself mid-sentence, and the jury gasps.

Stdlib only. No trailing newline. Verifies the written bytes by reading
them back before exiting.
"""

import os
import sys

TEXT = 'The judge asked how I plead. I said, "Guilty\u2014 I mean, innocent\u2014" and the jury gasped.'


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not (1 <= len(TEXT) <= 140):
        print(f"entry must be 1-140 characters, got {len(TEXT)}", file=sys.stderr)
        return 1
    if "\n" in TEXT or "\r" in TEXT:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != TEXT:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(TEXT)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
