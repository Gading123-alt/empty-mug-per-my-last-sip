"""Write the empty mug's 3 PM text to entry.txt (141 of 160 characters)."""

import os

TEXT = (
    "3:00 PM. empty since 11:47. I texted your boss 'per my last sip' "
    "and sent Mom a photo of my dry ring, HR just replied 'noted.' "
    "refill me now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
