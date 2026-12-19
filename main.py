from pathlib import Path
RECIPE = (
"Midnight Kitchen: beginner DIY perfume inspired by Black Opium's coffee-vanilla warmth. Makes 30g.\n"
"Ingredients: perfumer's alcohol 24.00g, coffee absolute 0.90g, vanilla absolute 1.20g, jasmine absolute 0.45g, orange blossom absolute 0.30g, pink pepper oil 0.15g, patchouli oil 0.60g, cedarwood oil 0.90g, benzoin resinoid 0.90g, distilled water 0.60g.\n"
"Steps: 1) Weigh on a 0.01g scale into a clean glass bottle. 2) Add absolutes, oils, resinoid first; swirl to dissolve. 3) Add alcohol slowly, cap, shake 1 minute. 4) Rest 48 hours, add water drop by drop, shake. 5) Macerate cool and dark 3-4 weeks, shaking every few days. 6) Chill overnight, filter through a coffee filter into a spray bottle. Sweet coffee opening, white flowers, warm vanilla-patchouli dry-down.\n"
"Safety: patch test inner elbow, wait 24h; stop if redness/itching. Avoid eyes, broken skin, children, flames. External use only; do not ingest.\n"
)
out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(RECIPE, encoding="utf-8")
print(len(RECIPE))
