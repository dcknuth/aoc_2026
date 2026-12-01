# Advent of Code day 1
from collections import Counter

filename = "day01.txt"

with open(filename) as f:
    ls = f.read().strip().split('\n')

ids = [int(x) for x in ls]
counts = Counter(ids)
total = 1
for count in counts.most_common(3):
    total = total * count[0]

print(total)

# Part 2
total = 1
least_counts = counts.most_common()
least_counts = least_counts[::-1]
for count in least_counts[:3]:
    total *= count[0]

print(total)
