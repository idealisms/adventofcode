import collections
import functools
import heapq
import itertools
import math
import re


inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().rstrip('\n')
# inp = '''7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3'''


edges = collections.defaultdict(set)
for line in inp.splitlines():
    src, dest_str = line.split('-')
    src = int(src)
    dests = set(map(int, dest_str.split(',')))
    edges[src] |= dests
    for dest in dests:
        edges[dest].add(src)
#print(edges)
grid = []
start = None
for node, dests in edges.items():
    if len(dests) == 2:
        start = node
        break
row = [start, list(edges[start])[0]]
while True:
    prev, cur = row[-2], row[-1]
    possible = edges[cur] - {prev}
    for p in possible:
        if len(edges[p]) == 4:
            continue
        row.append(p)
    if len(edges[row[-1]]) == 2:
        break

grid.append(row)
C = len(row)
row = [0] * C
row[0] = list(edges[grid[0][0]] - {grid[0][1]})[0]
grid.append(row)
while True:
    prev, cur = grid[-2][0], grid[-1][0]
    possible = edges[cur] - {prev}
    row = [0] * C
    grid.append(row)
    for p in possible:
        if len(edges[p]) == 4:
            continue
        row[0] = p
    if len(edges[row[0]]) == 2:
        break

grid[1][-1] = list(edges[grid[0][-1]] - {grid[0][-2]})[0]
R = len(grid)

#print(grid)
id2pos = {}
for r in range(1, R):
    for c in range(1, C):
        possible = list((edges[grid[r - 1][c]] & edges[grid[r][c - 1]]) - {grid[r - 1][c - 1]})
        #print(r, c, edges[grid[r - 1][c]], edges[grid[r][c - 1]], possible)
        assert len(possible) == 1
        grid[r][c] = possible[0]
        id2pos[possible[0]] = (r, c)

#print(grid)
# part 1
print(grid[R//2][C//2])

for i in (1, 2, 3, 2026):
    print(i, id2pos[i])

# 1 (13, 36)
# 2 (31, 7)
# 3 (4, 31)
# 2026 (19, 14)
#
# part 2: 41,52