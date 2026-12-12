import collections
from functools import cache
import heapq
import itertools
import math
import re


inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().rstrip('\n')
inp_test = '''Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##'''

room_strs = inp.split('\n\n\n')
rec_maps, mun_maps = {}, {}

for room_str in room_strs:
    tokens = room_str.split('\n\n')
    name = tokens[0][6]
    rec_maps[name] = tokens[1].splitlines()
    mun_maps[name] = tokens[2].splitlines()
S = len(list(mun_maps.values())[0])

DIRS = (
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
)
UP, RT, DN, LT = list(range(4))
DIR_POS = [
    (0, S // 2),
    (S // 2, S - 1),
    (S - 1, S // 2),
    (S // 2, 0),
]
DIR_DIRS = [
    (-1, 0),
    (0, 1),
    (1, 0),
    (0, -1),
]
OP_DIRS = [
    DN,
    LT,
    UP,
    RT,
]


@cache
def bfs(name, d):
    grid = mun_maps[name]
    q = collections.deque([(DIR_POS[d][0], DIR_POS[d][1], 0)])
    dists = {}
    while q:
        r, c, s = q.popleft()
        if r < 0 or r == S or c < 0 or c == S:
            continue
        if (r, c) in dists or grid[r][c] == '#':
            continue
        dists[(r, c)] = s
        for dr, dc in DIRS:
            q.append((r + dr, c + dc, s + 1))
    out = {}
    for ed in range(4):
        if ed == d:
            continue
        if DIR_POS[ed] in dists:
            out[ed] = dists[DIR_POS[ed]]
    return out

@cache
def door_dists(name, depth):
    if depth == 0:
        return [bfs(name, d) for d in range(4)]

    grid = rec_maps[name]
    q = collections.deque([(pt[0], pt[1], d, d, 0) for d, pt in enumerate(DIR_POS)])
    seen = set()
    out = [{} for _ in range(4)]
    while q:
        r, c, d, start, s = q.popleft()
        if r < 0 or r == S or c < 0 or c == S:
            continue
        if (start, r, c, d) in seen:
            continue
        seen.add((start, r, c, d))
        outs = door_dists(grid[r][c], depth - 1)[d]
        for ed, steps in outs.items():
            if (r, c) == DIR_POS[ed]:
                if ed != start:
                    out[start][ed] = s + steps
                continue
            dr, dc = DIR_DIRS[ed]
            q.append((r+dr, c+dc, OP_DIRS[ed], start, s + steps + 1))

    return out

print(door_dists('T', 9)[LT][RT])
