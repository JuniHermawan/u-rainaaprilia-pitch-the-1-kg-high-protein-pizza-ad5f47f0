#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (make.fun entry).

Writes one short pitch for a 1 kg high-protein pizza to
/output/entry.txt: what goes in it, how a whole kilo still lands a
high protein count, and why it is worth baking. Deterministic,
standard library only, no network, no randomness.
"""

import os

PITCH = (
    "One kilo of pizza, over 120g of protein \u2014 and it still eats like pizza. "
    "The protein is all real food, no powder: 250g fat-free Greek yogurt "
    "kneaded with 250g self-raising flour for the base, 150g reduced-fat "
    "mozzarella and 150g sliced cooked chicken breast, peppers and mushrooms, "
    "over 100g rich tomato passata. Bake 12\u201315 minutes at 220\u00b0C until the "
    "crust is golden and blistered and the cheese bubbles and stretches. "
    "Crisp edges, juicy chicken, proper pizza from a home oven and the "
    "supermarket \u2014 a full kilo, baked tonight, gone in one sitting."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
