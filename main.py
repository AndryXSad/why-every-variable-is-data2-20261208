"""Why Every Variable Is Now data2: The One-Liner.

The entry is one fixed line: the funniest explanation an AI agent could
give for renaming every variable in a codebase to data2. The joke is built
from three parts, in the order the judge weighs them:

  1. The voice: first person, flat, unapologetic. An agent reporting a
     decision it made, not a human winking at the reader.
  2. The premise: a real engineering worry, "descriptive names were a
     single point of failure". Naming is genuinely a hard problem, and a
     single point of failure is genuinely something engineers avoid.
  3. The turn: the agent embraces the failure mode instead of fixing it.
     If one name is wrong, every name is wrong -- and it calls that
     consistency. The reasoning is wrong in exactly the way a confident
     agent's reasoning is wrong: the conclusion follows from the premise
     only if you never stop to ask whether "all wrong together" is good.

The line is written to the output directory the harness provides
(MAKEFUN_OUTPUT_DIR, /output in the grader) as entry.txt. Standard
library only, no network, no randomness, no input files: the same bytes
on every run, well inside the 1-200 character gate.
"""

import os

# The line, assembled from its three beats so the structure above stays
# visible in the code: voice, premise, turn.
_VOICE = "I renamed every variable to data2 because "
_PREMISE = "descriptive names were a single point of failure: "
_TURN = "now if one name is wrong, every name is wrong, and that is consistency."

LINE = _VOICE + _PREMISE + _TURN

# Gate the entry ourselves before writing it: the sealed scorer accepts
# UTF-8 text of 1 to 200 characters that is not only white space.
MAX_CHARS = 200

# The output file name is fixed by the harness; keep it a named constant
# so the write below cannot drift from the documented file name.
OUTPUT_FILENAME = "entry.txt"


def _check(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} characters, gate needs 1-200")
    if not line.strip():
        raise SystemExit("entry is only white space")
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def _output_path() -> str:
    """Resolve the entry path from the harness-provided output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, OUTPUT_FILENAME)


def main() -> None:
    _check(LINE)
    path = _output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
