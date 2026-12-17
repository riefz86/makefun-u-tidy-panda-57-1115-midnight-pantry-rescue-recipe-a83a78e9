import os

ENTRY = """MIDNIGHT MISO-BUTTER NOODLES (1 bowl, 12 min)
100 g spaghetti or instant ramen (no seasoning packet)
20 g white miso + 15 g butter + 1 egg yolk
10 g soy sauce, 5 g sugar, 5 g rice vinegar
80 g frozen peas, 10 g chili crisp or chili oil
2 g black pepper, 5 g sesame seeds if you have them
1. Boil noodles in 1 L water + 5 g salt until 1 minute shy of the packet time; add peas for the last 60 seconds. Save 120 g pasta water, then drain.
2. Off the heat, whisk miso, butter, yolk, soy, sugar and vinegar with 60 g hot pasta water into a glossy sauce.
3. Toss noodles through the sauce 30 seconds, loosening with splashes of pasta water until every strand shines and clings.
4. Bowl up; spoon chili crisp over, crack black pepper, scatter sesame.
Pro tip: keep the pan off the heat in step 2 — residual warmth melts the butter and thickens the yolk without scrambling it, so the sauce coats like a carbonara instead of splitting."""

out = "/output/entry.txt"
try:
    os.makedirs("/output", exist_ok=True)
except OSError:
    os.makedirs("output", exist_ok=True)
    out = "output/entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
