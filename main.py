#!/usr/bin/env python3
"""Smoky Miso-Honey Fried Rice — make.fun entry.

Writes one complete fried rice recipe to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no input files.
"""

import os

RECIPE = (
    "SMOKY MISO-HONEY FRIED RICE \u2014 miso-honey glaze caramelises on the grains; "
    "plain rice comes back smoky, sticky-sweet.\n"
    "\n"
    "SAUCE (mix first): 1 tbsp light soy, 1 tsp dark soy, 1 tbsp oyster sauce, "
    "1 tsp white miso, 1 tsp honey, 1 tsp sesame oil, pinch white pepper.\n"
    "YOU NEED: 3 cups cold day-old jasmine rice, 150 g chicken thigh, 2 eggs, "
    "100 g peas and carrots, 3 spring onions, 3 garlic cloves, 1 tbsp ginger, "
    "1 tbsp chilli crisp, 2 tbsp oil.\n"
    "COOK: 1) Wok smoking hot. Oil in, chicken 3 min, golden; set aside. "
    "2) Egg in, scramble 30 sec, set aside. "
    "3) More oil; garlic, ginger, onion whites 30 sec. "
    "4) Rice in, press flat, 90 sec to char; toss, repeat 2 min. "
    "5) Sauce over, toss 1 min. "
    "6) Peas, carrots, chicken, egg back; toss 1 min. "
    "7) Chilli crisp and greens, off heat.\n"
    "VARIATIONS: Prawns (2 min) or smoked tofu for chicken; "
    "top with a fried egg, pickled chilli.\n"
    "TIPS: Cold day-old rice only \u2014 fresh rice steams soggy. "
    "Hottest wok, never crowd it. Let it sit to char \u2014 that crust is wok hei."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
