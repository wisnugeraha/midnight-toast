"""Midnight Honey-Chilli Crunch Toast — entry for The Midnight Toast Recipe Contest.

One slice of bread plus four ordinary pantry ingredients (salted butter,
crunchy peanut butter, honey, chilli flakes), ready in three minutes.
Writes the recipe to /output/entry.txt.
"""

ENTRY = "Midnight Honey-Chilli Crunch Toast — one thick slice of white bread, toasted until golden and crisp at the edges. Spread it hot with salted butter, then a thick layer of crunchy peanut butter. Drizzle honey over the top in a slow zigzag and scatter a pinch of chilli flakes. The honey melts into the warm peanut butter, the chilli wakes it all up, and the buttery crunch underneath holds everything together. Sweet, salty, spicy, crunchy — ready in three minutes, with nothing to wash up but the knife."

assert 1 <= len(ENTRY) <= 600
assert ENTRY.strip() == ENTRY
assert "\n" not in ENTRY
# Four pantry ingredients, counted: salted butter, crunchy peanut butter,
# honey, chilli flakes — nothing else leaves the cupboard.

try:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

print(ENTRY)
