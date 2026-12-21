#!/usr/bin/env python3
"""Sweet-Floral-Coffee Whisper — make.fun text micro entry."""

import argparse
import os
import stat
import sys

MAX_CHARS = 1000

ENTRY_TEXT = 'I whisk 2\u202fg almond, 1\u202fg coffee, 0.8\u202fg cacao, 0.6\u202fg vanilla, 0.5\u202fg tonka, 0.4\u202fg tuberose, 0.3\u202fg jasmine sambac into 30\u202fml high‑proof vodka, stir 2\u202fmin, seal 48\u202fh in a dark fridge, then filter onto a glass dropper bottle, let cure 14\u202fdays at 20\u202f°C. Before wearing, dilute 1\u202fdrop in 5\u202fml carrier oil, patch‑test 24\u202fh; if no irritation, apply sparingly to pulse points for a sweet‑floral‑coffee whisper.'


def resolve_output_path(output_arg):
    if output_arg:
        if output_arg.endswith(".txt"):
            return output_arg
        return os.path.join(output_arg, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--input", dest="input", default=None)
    parser.add_argument("--output", dest="output", default=None)
    args = parser.parse_args(argv)

    text = ENTRY_TEXT
    if len(text) > MAX_CHARS:
        print(f"entry too long: {len(text)} > {MAX_CHARS}", file=sys.stderr)
        return 1

    out_path = resolve_output_path(args.output)
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)

    # Exact write: plain open() (never mkstemp+replace, which would leave
    # the file mode 0600 and unreadable to the scorer running as another
    # uid), no trailing newline, then chmod 0644 so the scorer can read it.
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
