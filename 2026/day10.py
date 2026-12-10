import collections
import functools
import heapq
import itertools
import math
import re


inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().rstrip('\n')
# inp = '''###################
# #@#...#@....#@....#
# #.#.#.#.###.#.#####
# #...#.#.#.#.#.#...#
# #.#####.#.#.#.#.#.#
# #....S#...#S#...#S#
# ###################

# #########################
# #@..#.#@....#@..#.#@....#
# #.###.#.#####.#.#.#####.#
# #.....#.#...#.#.#.#.#...#
# #####.#.#.###.###.#.#.###
# #....S#....S#....S#....S#
# #########################

# #########################
# #@..#...#@....#.#@......#
# #.#.#.#.#.#####.#.#.#####
# #.#...#.#.#.....#.#.....#
# #.#######.#.###.#.#####.#
# #...#...#.#...#.#.#...#.#
# #.#.#.###.###.#.#.###.#.#
# #.#....S#.....#S#...#..S#
# #########################'''

# inp = '''#########################################################################
# #@....#@..#.#@....#@....#@....#@....#@....#@....#@#...#@....#@#.#.#@..#.#
# #.#####.#.#.#.#####.###.#.###.#.#########.#.#.###.#.#.#.###.#.#.#.#.###.#
# #.....#.#...#.#...#...#.#...#.#.....#.#...#.#...#.#.#.#.#.#.#.#...#.#...#
# #####.#.#####.###.#####.###.#.#.###.#.#.#.#.###.#.###.#.#.#.#.###.#.#.#.#
# #....S#....S#....S#....S#...#S#.#..S#...#S#.#..S#....S#...#S#....S#...#S#
# #########################################################################
# '''

regions = [reg.splitlines() for reg in inp.split('\n\n')]

DIRS = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
]

def bfs(region, r, c):
    seen = set()
    q = collections.deque([(r, c, 0)])
    while q:
        r, c, s = q.popleft()
        if (r, c) in seen or region[r][c] == '#':
            continue
        if region[r][c] == 'S':
            #print(r, c, s)
            return s
        seen.add((r, c))
        for dr, dc in DIRS:
            q.append((r + dr, c + dc, s + 1))
    raise Exception('should not get here')


def instructions(region):
    R, C = len(region), len(region[0])
    insts = 0
    for r in range(R):
        for c in range(C):
            if region[r][c] == '@':
                insts += bfs(region, r, c)
    return insts

part1 = math.prod(instructions(reg) for reg in regions)
print(part1)

def bfs2(region, starts):
    print('bfs2', len(starts))
    seen = set()
    q = collections.deque([(starts, 0)])
    while q:
        pts, s = q.popleft()
        if pts in seen:
            continue
        #print(s)
        if all(region[r][c] == 'S' for r, c in pts):
            print(s)
            return s
        seen.add(pts)
        for dr, dc in DIRS:
            npts = []
            for r, c in pts:
                if region[r + dr][c + dc] == '#':
                    npts.append((r, c))
                else:
                    npts.append((r + dr, c + dc))
            q.append((tuple(npts), s + 1))
    raise Exception('should not get here')


def astar(region, starts, ends):
    dist = {}
    for r, c in ends:
        q = collections.deque([(r, c, 0)])
        while q:
            r, c, s = q.popleft()
            if region[r][c] == '#' or (r, c) in dist:
                continue
            dist[(r, c)] = s
            for dr, dc in DIRS:
                q.append((r + dr, c + dc, s + 1))
    #print(dists)

    def h(pts):
        return max(dist[p] for p in pts)

    seen = set()
    hq = [(h(starts), 0, starts, 0)]
    while hq:
        _, _, pts, s = heapq.heappop(hq)
        if pts in seen:
            continue
        #print(s)
        if all(region[r][c] == 'S' for r, c in pts):
            print(s)
            return s
        seen.add(pts)
        for dr, dc in DIRS:
            npts = []
            for r, c in pts:
                if region[r + dr][c + dc] == '#':
                    npts.append((r, c))
                else:
                    npts.append((r + dr, c + dc))
            npts = tuple(npts)
            if npts not in seen:
                heapq.heappush(hq, (s + 1 + h(npts), -s, npts, s + 1))
    raise Exception('should not get here')


def instructions2(region):
    R, C = len(region), len(region[0])
    starts = []
    ends = []
    for r in range(R):
        for c in range(C):
            if region[r][c] == '@':
                starts.append((r, c))
            elif region[r][c] == 'S':
                ends.append((r, c))
    #s1 = bfs2(region, tuple(starts))
    s2 = astar(region, tuple(starts), tuple(ends))
    #print('done', s1, s2)
    return s2
    
part2 = math.prod(instructions2(reg) for reg in regions)
print(part2)
