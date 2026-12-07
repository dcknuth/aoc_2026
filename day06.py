# Advent of Code day 6
from time_it import time_it
import networkx as nx
from collections import defaultdict

filename = "day06.txt"

with open(filename) as f:
    ls = f.read().strip().split('\n')

@time_it
def part1():
    g = nx.Graph()
    for l in ls:
        n1, other_nodes = l.split('-')
        if ',' not in other_nodes:
            g.add_edge(n1, other_nodes)
        else:
            for n2 in other_nodes.split(','):
                g.add_edge(n1, n2)
    
    # now that we have our graph
    # find the corners, side midpoints and center
    corners = []
    for n, deg in g.degree():
        if deg == 2:
            corners.append(n)
    corner_paths = defaultdict(list)
    for i, c1 in enumerate(corners[:-1]):
        path_list = []
        for c2 in corners[i+1:]:
            path = nx.shortest_path(g, source=c1, target=c2)
            path_list.append((len(path), c2, path))
        for length, c2, p in path_list:
            corner_paths[c1].append((c2, p, length))
            corner_paths[c2].append((c1, p[::-1], length))
    # find midpoints of sides, midway between corners
    # we want the first corner and its opposite. They should have
    #  the same shortest two path target nodes
    midpoints = []
    shared_corners = []
    for i, c1 in enumerate(corner_paths.keys()):
        paths = sorted(corner_paths[c1], key=lambda x: x[2])
        if i == 0:
            for j in range(0, 2):
                c2, path, length = paths[j]
                shared_corners.append(c2)
                midpoints.append(((c1, c2, path[len(path)//2])))
        elif paths[0][0] in shared_corners and \
            paths[1][0] in shared_corners:
            for j in range(0, 2):
                c2, path, length = paths[j]
                midpoints.append(((c1, c2, path[len(path)//2])))
    # now the shortest path midpoint between two opposite midpoints
    c1, c2, mp_source = midpoints[0]
    for cur_c1, cur_c2, mp_target in midpoints[1:]:
        if cur_c1 not in [c1, c2] and cur_c2 not in [c1, c2]:
            path = nx.shortest_path(g, source=mp_source, target=mp_target)
            return(path[len(path)//2])
    return(-1)

@time_it
def part2():
    g = nx.Graph()
    for l in ls:
        n1, other_nodes = l.split('-')
        if ',' not in other_nodes:
            g.add_edge(n1, other_nodes)
        else:
            for n2 in other_nodes.split(','):
                g.add_edge(n1, n2)
    
    # now that we have our graph
    # find the corners, side midpoints and center
    corners = []
    for n, deg in g.degree():
        if deg == 2:
            corners.append(n)
    corner_paths = defaultdict(list)
    for i, c1 in enumerate(corners[:-1]):
        path_list = []
        for c2 in corners[i+1:]:
            path = nx.shortest_path(g, source=c1, target=c2)
            path_list.append((len(path), c2, path))
        for length, c2, p in path_list:
            corner_paths[c1].append((c2, p, length))
            corner_paths[c2].append((c1, p[::-1], length))
    # find midpoints of sides, midway between corners
    # we want the first corner and its opposite. They should have
    #  the same shortest two path target nodes
    midpoints = []
    shared_corners = []
    for i, c1 in enumerate(corner_paths.keys()):
        paths = sorted(corner_paths[c1], key=lambda x: x[2])
        if i == 0:
            for j in range(0, 2):
                c2, path, length = paths[j]
                shared_corners.append(c2)
                midpoints.append(((c1, c2, path[len(path)//2])))
        elif paths[0][0] in shared_corners and \
            paths[1][0] in shared_corners:
            for j in range(0, 2):
                c2, path, length = paths[j]
                midpoints.append(((c1, c2, path[len(path)//2])))
    # now the shortest path midpoint between two opposite midpoints
    c1, c2, mp_source = midpoints[0]
    for cur_c1, cur_c2, mp_target in midpoints[1:]:
        if cur_c1 not in [c1, c2] and cur_c2 not in [c1, c2]:
            path = nx.shortest_path(g, source=mp_source, target=mp_target)
            center = path[len(path)//2]
    
    # try picking a corner and building a grid from there
    # print(len(g)) # looks like each row will be 41 long for now
    m = [['.' for x in range(41)] for y in range(41)]
    # grab a corner and fill in the edges
    cur_node = corners[0]
    placed = set()
    m[0][0] = cur_node
    placed.add(cur_node)
    # first row L -> R
    for x in range(1,41):
        for neighbor in g.neighbors(cur_node):
            if len(list(g.neighbors(neighbor))) < 4 and neighbor not in placed:
                m[0][x] = neighbor
                cur_node = neighbor
                placed.add(neighbor)
                break
    # now down last column
    for y in range(1, 41):
        for neighbor in g.neighbors(cur_node):
            if len(list(g.neighbors(neighbor))) < 4 and neighbor not in placed:
                m[y][40] = neighbor
                cur_node = neighbor
                placed.add(neighbor)
                break
    # R -> L last row
    for x in range(39,-1,-1):
            for neighbor in g.neighbors(cur_node):
                if len(list(g.neighbors(neighbor))) < 4 and neighbor not in placed:
                    m[40][x] = neighbor
                    cur_node = neighbor
                    placed.add(neighbor)
                    break
    # and back up the first column from the bottom
    for y in range(39, 0, -1):
            for neighbor in g.neighbors(cur_node):
                if len(list(g.neighbors(neighbor))) < 4 and neighbor not in placed:
                    m[y][0] = neighbor
                    cur_node = neighbor
                    placed.add(neighbor)
                    break
    # now we should be able to go row-by-row filling in the missing ones
    for y in range (39):
        for x, cur_node in enumerate(m[y]):
            if x > 0 and x < 40:
                for neighbor in g.neighbors(cur_node):
                    if neighbor not in placed:
                        m[y+1][x] = neighbor
                        placed.add(neighbor)
    # our matrix should be all filled in
    # print(len(placed))
    # where are 1, 2, and 3? They need to be in positions outside our
    #  matrix size. So we will look for an ordering match and then try
    #  an xy shift. This assumes all edges are length 1 as in the example
    import numpy as np
    m = [[int(i) for i in row] for row in m]
    a = np.array(m)
    
    def GoodOrder(p1, p2, p3):
        t1 = (47,30)
        t2 = (29,59)
        t3 = (56,35)
        if p2[0] < p1[0] and p1[0] < p3[0] and p1[1] < p3[1] and p3[1] < p2[1]:
            return(True)
        return(False)

    for cur_a in [a, np.fliplr(a)]:
        for k in range(4):
            temp_a = np.rot90(cur_a, k)
            p1 = np.argwhere(temp_a == 1)[0]
            p2 = np.argwhere(temp_a == 2)[0]
            p3 = np.argwhere(temp_a == 3)[0]
            if GoodOrder(p1, p2, p3):
                p2026 = np.argwhere(temp_a == 2026)[0]
                return(f"{p2026[0]+20},{p2026[1]+26}")

print(part1())
print(part2())
