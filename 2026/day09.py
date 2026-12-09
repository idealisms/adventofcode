import collections
import functools
import heapq
import itertools
import math
import re


inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().rstrip('\n')
# inp = '''...#..
# ......
# F...F.
# L..7..
# ......
# ...#..'''
inp = '''..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........'''

grid = []
for line in inp.splitlines():
    grid.append(list(line))

R, C = len(grid), len(grid[0])

UP, RT, DN, LT = tuple(range(4))
OBS, CON, UNK = tuple(range(3))
def get_cell(r, c, dr):
    if r < 0 or r == R or c < 0 or c == C or grid[r][c] == '#':
        return OBS
    if grid[r][c] == '.':
        return UNK
    if ((dr == UP and grid[r][c] in '7F|') or
        (dr == DN and grid[r][c] in 'LJ|') or
        (dr == LT and grid[r][c] in 'LF-') or
        (dr == RT and grid[r][c] in '7J-')):
        return CON
    return OBS

def get_pipe(up, rt, dn, lt):
    if CON == up == rt or (CON == up and OBS == lt == dn) or (CON == rt and OBS == lt == dn) or (OBS == lt == dn):
        return 'L'
    elif CON == up == dn or (CON == up and OBS == lt == rt) or (CON == dn and OBS == lt == rt) or (OBS == lt == rt):
        return '|'
    elif CON == up == lt or (CON == up and OBS == dn == rt) or (CON == lt and OBS == dn == rt) or (OBS == dn == rt):
        return 'J'
    elif CON == rt == dn or (CON == dn and OBS == lt == up) or (CON == rt and OBS == lt == up) or (OBS == lt == up):
        return 'F'
    elif CON == rt == lt or (CON == lt and OBS == dn == up) or (CON == rt and OBS == dn == up) or (OBS == dn == up):
        return '-'
    elif CON == dn == lt or (CON == lt and OBS == rt == up) or (CON == dn and OBS == rt == up) or (OBS == rt == up):
        return '7'
    return '.'

changes = True
while changes:
    changes = False
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch != '.':
                continue
            up, rt, dn, lt = get_cell(r - 1, c, UP), get_cell(r, c + 1, RT), get_cell(r + 1, c, DN), get_cell(r, c - 1, LT)
            counts = collections.Counter((up, rt, dn, lt))
            if counts[CON] > 2:
                print(r, c, up, rt, dn, lt)
                raise "Too many connections"
            if counts[OBS] > 2:
                print(r, c, up, rt, dn, lt)
                raise "Too many obstructions"
            grid[r][c] = get_pipe(up, rt, dn, lt)
            if grid[r][c] != '.':
                changes = True

TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}
part1 = 0
empties = set()
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch == '.':
            empties.add((r, c))
        if ch in '#.':
            continue
        part1 += TIMES[ch] * (r + 1 + (1000 * c))
print(part1)

def find_exit(r, c, from_dir):
    while grid[r][c] != '.':
        if grid[r][c] in '|LJ' and from_dir != UP:
            r -= 1
            from_dir = DN
        elif grid[r][c] in '-FL' and from_dir != RT:
            c += 1
            from_dir = LT
        elif grid[r][c] in '|F7' and from_dir != DN:
            r += 1
            from_dir = UP
        elif grid[r][c] in '-7J' and from_dir != LT:
            c -= 1
            from_dir = RT
        else:
            print(r, c, from_dir)
            raise "Shouldn't be here"
    return r, c, from_dir

exits = {} # r, c, from_dir: r, c, from_dir
for r, c in empties:
    if get_cell(r - 1, c, UP) == CON:
        exits[(r - 1, c, DN)] = find_exit(r - 1, c, DN)
    if get_cell(r + 1, c, DN) == CON:
        exits[(r + 1, c, UP)] = find_exit(r + 1, c, UP)
    if get_cell(r, c - 1, LT) == CON:
        exits[(r, c - 1, RT)] = find_exit(r, c - 1, RT)
    if get_cell(r, c + 1, RT) == CON:
        exits[(r, c + 1, LT)] = find_exit(r, c + 1, LT)

start_r = start_c = start_from_dir = None
for r, c in empties:
    up, rt, dn, lt = get_cell(r - 1, c, UP), get_cell(r, c + 1, RT), get_cell(r + 1, c, DN), get_cell(r, c - 1, LT)
    if CON in (up, rt, dn, lt):
        start_r, start_c = r, c
        if up == CON:
            start_from_dir = UP
        elif rt == CON:
            start_from_dir = RT
        elif dn == CON:
            start_from_dir = DN
        elif lt == CON:
            start_from_dir = LT
        break

def pc(c):
    return ['OBS', 'CON', 'UNK'][c]

def pd(d):
    return ['UP', 'RT', 'DN', 'LT'][d]

def pg():
    for row in grid:
        print(''.join(row))

def bt(r, c, from_dir):
    pt = (r, c)
    if pt not in empties:
        return False

    up, rt, dn, lt = get_cell(r - 1, c, UP), get_cell(r, c + 1, RT), get_cell(r + 1, c, DN), get_cell(r, c - 1, LT)
    counts = collections.Counter((up, rt, dn, lt))

    if len(empties) == 1:
        if counts[CON] == 2:
            grid[r][c] = get_pipe(up, rt, dn, lt)
            return True
        return False

    empties.remove(pt)
    print(len(empties))

    # TODO: Try connecting to the left or right exit in this region of dots.


    grid[r][c] = '.'
    empties.add(pt)
    #print('back', pt)
    return False

print('start', start_r, start_c, start_from_dir)
print(bt(start_r, start_c, start_from_dir))
pg()

part2 = 0
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch in '#.':
            continue
        part2 += TIMES[ch] * (r + 1 + (1000 * c))
print(part2)
