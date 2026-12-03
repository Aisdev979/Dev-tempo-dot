# Engineered by Omonire (github.com/omonire)
# Challenge 008 - Chart with st-core.fscss v2

# This script compiles style.fscss into normal style.css.
# Run: python build_style.py

from pathlib import Path

import fscss

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "style.fscss"
OUTPUT = HERE / "style.css"


def main():
    # compile_file() turns FSCSS into CSS that browsers can read.
    result = fscss.compile_file(SOURCE, OUTPUT)
    print(result)


if __name__ == "__main__":
    main()
