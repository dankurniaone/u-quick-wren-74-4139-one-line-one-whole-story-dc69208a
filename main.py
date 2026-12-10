"""One Line, One Whole Story — round 2.

Mechanism: ritual inversion. A lighthouse keeper keeps a nightly ritual
for a ship already lost; the night the ritual fails, the failure itself
is what saves someone. The ending reframes the whole line: the light was
never what saved anyone. R2 changes the mechanism from r1 (grief plus a
public-document reveal) to ritual plus inversion.
"""

import os

LINE = (
    "The lighthouse keeper lit the lamp every night for the ship that "
    "sank in 1912, and the night he forgot, a fishing boat found the "
    "shore in the dark."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
