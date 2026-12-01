from math import prod
from collections import Counter

filename = "input.txt"

with open(filename) as f:
    most_common = Counter([int(l) for l in f if l]).most_common()

print(f"Part 1: {prod(a for a,_ in most_common[:3])}")
print(f"Part 2: {prod(a for a,_ in most_common[-3:])}")
