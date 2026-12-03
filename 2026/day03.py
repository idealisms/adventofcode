import collections
import heapq
import itertools
import math
import re

inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().strip()
grid = inp.splitlines()
R, C = len(grid), len(grid[0])
trees = [[] for _ in range(R)]
for r, row in enumerate(inp.splitlines()):
    for c, ch in enumerate(row):
        if ch == '#':
            trees[r].append(c)

part1 = 0
for r_top, row in enumerate(trees):
    for i, c_left in enumerate(row):
        for j in range(i + 1, len(row)):
            c_right = row[j]
            r_bottom = r_top + (c_right - c_left)
            if r_bottom >= R:
                continue
            if grid[r_bottom][c_left] == '#' == grid[r_bottom][c_right]:
                part1 += 1
print(part1)

trees = set()
for r, row in enumerate(inp.splitlines()):
    for c, ch in enumerate(row):
        if ch == '#':
            trees.add((r, c))
sorted_trees = sorted(trees)
N = len(sorted_trees)
part2 = 0
for i, tl in enumerate(sorted_trees):
    for j in range(i + 1, N):
        tr = sorted_trees[j]
        dr, dc = tr[0] - tl[0], tr[1] - tl[1]
        br = (tr[0] + dc, tr[1] - dr)
        bl = (tl[0] + dc, tl[1] - dr)
        if br in trees and bl in trees:
            part2 += 1
print(part2 // 2)