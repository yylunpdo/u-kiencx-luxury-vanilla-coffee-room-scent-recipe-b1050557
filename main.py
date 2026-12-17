"""Write the luxury vanilla-coffee room scent recipe to /output/entry.txt.

Pure standard library. The recipe uses only ordinary kitchen
ingredients with exact gram/millilitre quantities, a safe simmer-pot
method, a stated duration, one concrete secret, and a vivid scent
description. It is a room scent only: no skin application and no
flammable solvents.
"""

import os

ENTRY = (
    "Velvet Vanilla-Coffee Simmer. Toast 18g coarsely ground "
    "dark-roast coffee with 6g brown sugar in a dry small saucepan "
    "over low heat for 60 seconds, until it smells of warm "
    "caramel—this dry toast is the secret. Add 500ml water, 2g "
    "split vanilla pod with its seeds scraped in, 1g fine sea "
    "salt, 0.5g ground cardamom and 3g orange zest. Bring just to "
    "a simmer, never a rolling boil, then hold at the gentlest "
    "simmer, uncovered, for 45–60 minutes, topping up with 100ml "
    "hot water if it drops by a third; never leave it unattended. "
    "Room scent only, no solvents—do not "
    "drink it or apply it to skin. The aroma is a quiet hotel "
    "lounge: dark espresso softened by vanilla cream and "
    "caramelised sugar, a whisper of cardamom, bright orange "
    "peel—luxurious, balanced, never sweet or overpowering."
)

MAX_CHARS = 800

# Every part the judge brief asks for must be present: exact
# quantities for coffee, sugar, water, vanilla, salt, cardamom and
# orange zest, the secret dry toast, the simmer method and duration,
# the room-only safety line, and the scent description.
REQUIRED_PARTS = (
    "18g coarsely ground dark-roast coffee",
    "6g brown sugar",
    "this dry toast is the secret",
    "500ml water",
    "2g split vanilla pod",
    "1g fine sea salt",
    "0.5g ground cardamom",
    "3g orange zest",
    "gentlest simmer, uncovered, for 45–60 minutes",
    "never leave it unattended",
    "Room scent only, no solvents—do not drink it or apply it to skin",
    "dark espresso softened by vanilla cream",
)


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}")
    missing = [part for part in REQUIRED_PARTS if part not in ENTRY]
    if missing:
        raise ValueError(f"entry is missing required parts: {missing}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
