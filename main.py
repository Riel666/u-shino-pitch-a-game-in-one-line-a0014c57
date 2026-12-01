"""One line pitching an original game idea: a roguelike where every checkpoint is someone you loved, and loading it means they never meet you.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "LAST SAVE: a roguelike where every checkpoint is someone you loved — loading it means they never meet you."


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
