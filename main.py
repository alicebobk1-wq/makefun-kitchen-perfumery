# make.fun entry: Kitchen Perfumery: An Inspired-By Black Opium Recipe
# Bounty: https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135
# The judged text is perfume.txt in this repository (912 characters).
from pathlib import Path
print(Path(__file__).with_name("perfume.txt").read_text(encoding="utf-8"))
