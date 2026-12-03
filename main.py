import os

RECIPE = """Miso-Chilli Crisp Fried Rice (serves 2)
400g cold cooked jasmine rice, loosened.
Sauce: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp miso, 1 tsp sugar, 1/2 tsp white pepper, 1 tsp sesame oil.
Protein: 150g chicken thigh, 1cm cubes + pinch salt. Veg: 100g peas, 80g carrot dice, 4 scallions, whites/greens apart. Egg: 2 beaten + pinch salt.
Aromatics: 3 garlic minced, 1 tbsp grated ginger, 1 chilli sliced, 2 tbsp oil, 1 tbsp chilli crisp, 1/2 lime zest, 2 tbsp fried shallots.
1 Stir sauce till miso dissolves. Wok high 1min smoking, 1 tbsp oil, chicken 3min golden; out.
2 Medium-high, 1 tbsp oil, garlic/ginger/chilli/whites 30s; carrot 1min, peas 30s.
3 Egg in, scramble 20s. Rice in, press flat 1min crisp edges, toss high 2min.
4 Sauce round wok edge, sizzle-toss 1min. Chicken back, chilli crisp, zest, greens 20s; shallots on top.
Variations: prawns 150g 90s; tofu 150g crisp 4min + 1 tsp miso.
Tips: cold dry rice + hot wok = separate; sauce on edge = smoky not soggy; single layer, toss late.
"""

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
