"""Write the Best Excuse v3 one-liner to entry.txt.

Gate contract (competition.yaml): entry.txt is UTF-8 text of 1 to 140
characters, not only whitespace. The line is 138 characters and is written
with no trailing newline.
"""

import os

LINE = "I hit print at 11:57, it jammed on page 2 of 9, reprinted page 1 three times, and the error log blamed me for the 11:59 deadline at 11:58."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
