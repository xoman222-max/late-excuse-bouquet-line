"""Write one excuse for being late (133 chars, within the 140-char gate)."""

import os

EXCUSE = (
    "Sorry I'm late — I got caught in a wedding photo on the stairs, "
    "and the photographer made me hold the bride's bouquet for 12 minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
