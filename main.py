"""One-pack ramen upgrade: emit the finished bowl write-up as a text file.

The program keeps the whole recipe in one constant, picks the output
folder from the environment when the grader supplies one, and otherwise
falls back to the plain /output directory. Nothing here touches the
network and nothing is random, so repeated runs produce the same file.
"""

import os
from pathlib import Path


RECIPE = """MISO-BUTTER CHICKEN RAMEN

Broth boost: 1 pack chicken instant noodles + seasoning, 1 tsp white miso, 1 tsp soy sauce, 1 tsp butter, 1/2 tsp chilli crisp, pinch sugar.
Protein: 60 g sliced chicken thigh. Vegetables: 40 g shredded cabbage, 30 g sliced mushrooms, 2 spring onions. Egg: 1 egg, soft-boiled. Toppings: 1 tsp sesame seeds, 1 lime wedge.

Boil 400 ml water; cook noodles 2 min. Stir in seasoning, miso, soy and sugar. Add chicken and mushrooms; simmer medium 2 min. Add cabbage, cook 30 sec. Stir butter in off the heat. Boil egg 6 min separately; peel, halve. Bowl it up; top with egg, spring onions, sesame, chilli crisp and lime.

Variations: (1) Swap chicken for 80 g pan-fried tofu + 1 tsp peanut butter in the broth. (2) Swap miso for 1 tsp gochujang for a spicy Korean bowl.
Tips: (1) Cook noodles 30 sec under pack time so they stay springy. (2) Add miso off the boil to keep its aroma. (3) Taste before adding soy - the pack is already salty."""


def check_text(text: str) -> None:
    """Refuse to write anything empty or outside the 1-1000 char gate."""
    if not text:
        raise ValueError("recipe text is empty, refusing to write")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe is {len(text)} characters, outside 1-1000")


def pick_folder() -> Path:
    """Return the folder the entry file belongs in."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    check_text(RECIPE)
    folder = pick_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    print(f"Wrote {target} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
