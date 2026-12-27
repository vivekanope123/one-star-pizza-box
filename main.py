"""One Star: Ambience, Thick -- a smoke detector reviews dinner.

Gate: /output/entry.txt, UTF-8, 1-180 characters, one line.
Judge order from RULES.txt: a restaurant review in the
smoke detector's voice first, then a fast laugh, a vivid
kitchen picture, universal relatability, and crisp wording.
Drafts are scored in that order.  The winner opens with the
verdict, reviews ambience and service like a critic, and
ends on the meatballs' final form: coal.  The pizza-box fan
is the detail every home cook has lived.
"""
import os

# (text, review_voice, fast_laugh, vivid, relatable, crisp)
DRAFTS = [
    (
        "One star. Ambience: thick. Service: a man fanning "
        "me with a pizza box while the meatballs completed "
        "their journey to coal.",
        5, 5, 5, 5, 5,
    ),
    (
        "Five alarms out of five: the salmon wore a black "
        "crust nobody ordered, and I sang until the "
        "neighbours brought wine and a fan.",
        5, 4, 5, 4, 4,
    ),
    (
        "One star: the garlic bread achieved charcoal, the "
        "chicken triggered my solo, and the chef waved a "
        "tea towel at me like I was the fire.",
        5, 5, 4, 5, 4,
    ),
    (
        "I have reviewed 400 dinners from this ceiling. "
        "Tonight's toast was the first course the fire "
        "brigade nearly got to taste.",
        4, 4, 4, 4, 5,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)
LIMIT = 180  # the sealed gate: 1..180 UTF-8 characters


def score(draft):
    return sum(w * s for w, s in zip(WEIGHTS, draft[1:]))


def chosen_text():
    # Gate-check every draft first: only a valid one-line
    # review may reach the judge, however funny a longer
    # draft might be.
    valid = [d for d in DRAFTS
             if 1 <= len(d[0]) <= LIMIT and "\n" not in d[0]
             and d[0].strip()]
    assert valid, "no draft clears the gate"
    ranked = sorted(valid, key=lambda d: (score(d), -len(d[0])),
                    reverse=True)
    return ranked[0][0]


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_text())


if __name__ == "__main__":
    main()
