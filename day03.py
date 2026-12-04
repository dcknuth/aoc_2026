# Advent of Code day 3
from time import perf_counter
from collections import Counter
filename = "day03.txt"

with open(filename) as f:
    ls = f.read().strip().split('\n')

T0 = perf_counter()
trees = []
tree_counts = Counter()
for y, line in enumerate(ls):
    for x, c in enumerate(line):
        if c == '#':
            trees.append((y, x))
            tree_counts[(y, x)] += 1

num_squares = 0
# count squares from top-left corner, line by line
for i, (tree_y, tree_x) in enumerate(trees):
    j = 1
    while i+j < len(trees) and trees[i+j][0] == tree_y:
        dist = trees[i+j][1] - tree_x
        if tree_counts[(tree_y+dist, tree_x)] > 0 and \
            tree_counts[(tree_y+dist, tree_x+dist)] > 0:
            num_squares += 1
        j += 1
T1 = perf_counter()
print(f"{num_squares} in {T1-T0} seconds")

# Part 2
# Same approach, but now we need to swing arcs to find the second point
#  instead of assuming it has to be on the same y line
T0 = perf_counter()
num_squares = 0
for tree_y, tree_x in trees:
    side_len = 1
    while side_len < len(ls[0]) or side_len < len(ls):
        for y in range(0, side_len):
            x = side_len - y
            # is there a second tree
            t2_y = tree_y + y
            t2_x = tree_x + x
            if tree_counts[(t2_y, t2_x)] > 0:
                # is there a third tree
                t3_y = t2_y + x
                t3_x = t2_x - y
                if tree_counts[(t3_y, t3_x)] > 0:
                    # is there a fourth tree
                    t4_y = t3_y - y
                    t4_x = t3_x - x
                    if tree_counts[(t4_y, t4_x)] > 0:
                        num_squares += 1
        side_len += 1
T1 = perf_counter()
print(f"{num_squares} in {T1-T0} seconds")
