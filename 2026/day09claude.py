import collections
import functools
import heapq
import itertools
import math
import re


inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().rstrip('\n')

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

DELTA = {UP: (-1, 0), RT: (0, 1), DN: (1, 0), LT: (0, -1)}
PIPE = {frozenset((UP, DN)): '|', frozenset((LT, RT)): '-',
        frozenset((UP, RT)): 'L', frozenset((UP, LT)): 'J',
        frozenset((DN, RT)): 'F', frozenset((DN, LT)): '7'}

# connected regions of dots
regions, seen = [], set()
for p in sorted(empties):
    if p in seen: continue
    reg, stack = [], [p]; seen.add(p)
    while stack:
        r, c = stack.pop(); reg.append((r, c))
        for dr, dc in DELTA.values():
            q = (r + dr, c + dc)
            if q in empties and q not in seen:
                seen.add(q); stack.append(q)
    regions.append(sorted(reg))

def solve_region(reg):
    """Enumerate every way to give each dot a pipe so all pipe ends touching
    the region are used and no loop is made purely of dots.  Returns
    {pairing: [assignment, ...]} where pairing is a frozenset of exit pairs."""
    cells = set(reg)
    # status of each side of each dot: CON (must connect), OBS (can't), UNK (dot neighbour)
    side = {(p, d): get_cell(p[0] + DELTA[d][0], p[1] + DELTA[d][1], d) for p in reg for d in range(4)}
    edge = {}   # (p, d) -> bool, for dot-dot edges (stored both ways)
    order = reg  # row-major
    sols = []

    def deg_ok(p, final):
        n = 0; undecided = 0
        for d in range(4):
            s = side[(p, d)]
            if s == CON: n += 1
            elif s == UNK:
                v = edge.get((p, d))
                if v is None: undecided += 1
                elif v: n += 1
        return n <= 2 and (n + undecided >= 2) and (not final or n == 2)

    def rec(i):
        if i == len(order):
            sols.append(dict(edge)); return
        p = order[i]
        # decide RT and DN edges of p (UP/LT already decided by earlier cells)
        opts = []
        for d in (RT, DN):
            opts.append([None] if side[(p, d)] != UNK else [False, True])
        for vr, vd in itertools.product(*opts):
            setd = []
            for d, v in ((RT, vr), (DN, vd)):
                if v is None: continue
                q = (p[0] + DELTA[d][0], p[1] + DELTA[d][1])
                edge[(p, d)] = v; edge[(q, (d + 2) % 4)] = v
                setd.append((p, d)); setd.append((q, (d + 2) % 4))
            ok = deg_ok(p, True)
            if ok:
                for d in (RT, DN):
                    if side[(p, d)] == UNK:
                        q = (p[0] + DELTA[d][0], p[1] + DELTA[d][1])
                        if not deg_ok(q, False): ok = False
            if ok: rec(i + 1)
            for k in setd: del edge[k]

    rec(0)
    out = collections.defaultdict(list)
    for e in sols:
        conns = {p: [d for d in range(4) if side[(p, d)] == CON or e.get((p, d))] for p in reg}
        # trace from each exit
        pairs, used = set(), set()
        for p in reg:
            for d in conns[p]:
                if side[(p, d)] != CON or (p, d) in used: continue
                q, came = p, d
                while True:
                    used.add(q)
                    nd = [x for x in conns[q] if x != came][0]
                    if side[(q, nd)] == CON:
                        used.add((q, nd)); pairs.add(frozenset(((p, d), (q, nd)))); break
                    q = (q[0] + DELTA[nd][0], q[1] + DELTA[nd][1]); came = (nd + 2) % 4
        if len(used & cells) != len(cells):   # some dots form a closed loop on their own
            continue
        out[frozenset(pairs)].append({p: PIPE[frozenset(conns[p])] for p in reg})
    return out

cands = []
for i, reg in enumerate(regions):
    res = solve_region(reg)
    uniq = [(pairing, fills[0]) for pairing, fills in res.items() if len(fills) == 1]
    cands.append(uniq)
hist = collections.Counter(len(u) for u in cands)
print('regions', len(regions), 'unique-fill candidates per region:', dict(sorted(hist.items())))

def single_loop():
    pipes = [(r, c) for r in range(R) for c in range(C) if grid[r][c] not in '#.']
    r, c = pipes[0]; ch = grid[r][c]
    d = [x for x in range(4) if x in {'|':(UP,DN),'-':(LT,RT),'L':(UP,RT),'J':(UP,LT),'F':(DN,RT),'7':(DN,LT)}[ch]][0]
    n = 0; sr, sc = r, c
    while True:
        n += 1
        r, c = r + DELTA[d][0], c + DELTA[d][1]
        if not (0 <= r < R and 0 <= c < C) or grid[r][c] in '#.': return False
        opens = {'|':(UP,DN),'-':(LT,RT),'L':(UP,RT),'J':(UP,LT),'F':(DN,RT),'7':(DN,LT)}[grid[r][c]]
        back = (d + 2) % 4
        if back not in opens: return False
        d = opens[0] if opens[1] == back else opens[1]
        if (r, c) == (sr, sc): return n == len(pipes)


# --- combine regions with a union-find that refuses to close a loop early ---
OPENS = {'|':(UP,DN),'-':(LT,RT),'L':(UP,RT),'J':(UP,LT),'F':(DN,RT),'7':(DN,LT)}
def chain_end(p, d):
    """Exit (dot p, pipe in direction d): follow the pipe to the exit at its other end."""
    r, c = p[0] + DELTA[d][0], p[1] + DELTA[d][1]; back = (d + 2) % 4
    while grid[r][c] != '.':
        o = OPENS[grid[r][c]]; d = o[0] if o[1] == back else o[1]
        r, c = r + DELTA[d][0], c + DELTA[d][1]; back = (d + 2) % 4
    return ((r, c), back)

parent, size, hist_ = {}, {}, []
def find(x):
    while parent[x] != x: x = parent[x]
    return x
def union(a, b):
    a, b = find(a), find(b)
    if a == b: return False
    if size[a] < size[b]: a, b = b, a
    parent[b] = a; size[a] += size[b]; hist_.append(b); return True
def undo():
    b = hist_.pop(); a = parent[b]; size[a] -= size[b]; parent[b] = b

all_exits = [(p, d) for reg in regions for p in reg for d in range(4)
             if get_cell(p[0] + DELTA[d][0], p[1] + DELTA[d][1], d) == CON]
for x in all_exits: parent[x] = x; size[x] = 1
for x in all_exits:
    y = chain_end(*x)
    if find(x) != find(y): union(x, y)
hist_.clear()
total_pairs = len(all_exits) // 2
placed = [0]

order = sorted(range(len(regions)), key=lambda i: len(cands[i]))
solutions = []
def search(k):
    if k == len(order):
        solutions.append([chosen[i] for i in range(len(regions))]); return len(solutions) >= 2
    i = order[k]
    for pairing, fill in cands[i]:
        n = 0; ok = True
        for pr in pairing:
            a, b = tuple(pr)
            if union(a, b): n += 1
            elif placed[0] + n + 1 == total_pairs: pass   # closing the one big loop at the very end
            else: ok = False; break
        if ok:
            placed[0] += len(pairing); chosen[i] = fill
            if search(k + 1): return True
            placed[0] -= len(pairing)
        for _ in range(n): undo()
    return False
chosen = {}
search(0)
print('single-loop solutions found (stopping at 2):', len(solutions))
if solutions:
    for fill in solutions[0]:
        for (r, c), ch in fill.items(): grid[r][c] = ch
    TIMES = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    print('part2', sum(TIMES[ch] * (r + 1 + 1000 * c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch in TIMES))
    print('dots left:', sum(row.count('.') for row in grid))
