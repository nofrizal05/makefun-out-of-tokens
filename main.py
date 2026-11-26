# SPDX-License-Identifier: MIT
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one funny one-line error message an AI agent shows when it
runs out of tokens mid-sentence, to /output/entry.txt.
Python standard library only.
"""

import os

# The entry: a flat error message that turns into the joke by breaking
# off mid-sentence, exactly as an agent out of tokens would. The trailing
# em dash is the cut-off itself — the sentence never gets to finish,
# because the tokens ran out right there.
LINE = "Error 402: brilliance interrupted. The punchline was excellent. You will have to take my word for\u2014"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
