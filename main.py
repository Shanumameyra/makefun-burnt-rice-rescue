# SPDX-License-Identifier: MIT
"""Save the Burnt Rice: three-step kitchen rescue entry."""

import os

STEPS = (
    "1. Heat off, lid off, pot on a cold wet towel. Never stir: smoke climbs through the grains.\n"
    "2. Skim the pale top shallowly into a warm bowl, leaving a finger-deep layer over the crust.\n"
    "3. Lay bread on top, cover 5 minutes to absorb burnt smell; discard, fluff with a fork.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STEPS)


if __name__ == "__main__":
    main()
