# Advent of Code day 2
filename = "day02.txt"
waypoints = ["r", "o", "y", "g", "b", "v"]

with open(filename) as f:
    ls = f.read().strip()

cur_pos = 0
total = 0

for c in ls:
    cur_pos = (cur_pos + 1) % 6
    total += 1
    while waypoints[cur_pos] != c:
        cur_pos = (cur_pos + 1) % 6
        total += 1

print(total)

# Part 2
from collections import Counter
total = 0

counts = Counter(ls)
total += counts['r'] * 6
next_best = 5
for i in range(5, 0, -1):
    if counts[waypoints[i]] != 0:
        total += next_best
        total += (counts[waypoints[i]] - 1) * 6
        next_best = 5
    else:
        next_best -= 1
print(total)
