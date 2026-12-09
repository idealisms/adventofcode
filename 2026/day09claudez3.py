import re
import time

import z3

inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().rstrip('\n')
grid = [list(line) for line in inp.splitlines()]
R, C = len(grid), len(grid[0])

UP, RT, DN, LT = range(4)
DELTA = {UP: (-1, 0), RT: (0, 1), DN: (1, 0), LT: (0, -1)}
OPENS = {'|': (UP, DN), '-': (LT, RT), 'L': (UP, RT), 'J': (UP, LT), 'F': (DN, RT), '7': (DN, LT)}
PIPE = {frozenset(v): k for k, v in OPENS.items()}
TIMES = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

cells = [(r, c) for r in range(R) for c in range(C) if grid[r][c] != '#']
cellset = set(cells)

# One boolean per edge between two neighbouring non-'#' cells.
edge = {}  # frozenset({a, b}) -> Bool
def neighbours(p):
    for d, (dr, dc) in DELTA.items():
        q = (p[0] + dr, p[1] + dc)
        if q in cellset:
            yield d, q
for p in cells:
    for d, q in neighbours(p):
        key = frozenset((p, q))
        if key not in edge:
            edge[key] = z3.Bool(f'e_{min(p, q)}_{max(p, q)}')

s = z3.Solver()
for p in cells:
    nbrs = dict(neighbours(p))
    ch = grid[p[0]][p[1]]
    if ch == '.':
        # Every empty cell gets exactly two connections.
        s.add(z3.PbEq([(edge[frozenset((p, q))], 1) for q in nbrs.values()], 2))
    else:
        # Existing pipes: their open sides must connect, every other side must not.
        for d in range(4):
            q = nbrs.get(d)
            if d in OPENS[ch]:
                if q is None:
                    raise ValueError(f'pipe at {p} points at a wall')
                s.add(edge[frozenset((p, q))])
            elif q is not None:
                s.add(z3.Not(edge[frozenset((p, q))]))

def loops(m):
    """Split the model's true edges into loops; returns a list of cell sets."""
    adj = {p: [] for p in cells}
    for key, v in edge.items():
        if z3.is_true(m.eval(v, model_completion=True)):
            a, b = tuple(key)
            adj[a].append(b)
            adj[b].append(a)
    seen, out = set(), []
    for p in cells:
        if p in seen:
            continue
        comp, stack = set(), [p]
        seen.add(p)
        while stack:
            x = stack.pop()
            comp.add(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        out.append(comp)
    return out, adj

# Lazy subtour elimination: whenever the solution has several loops, require each
# loop's cells to have at least two edges leaving them, and solve again.
t0 = time.time()
rounds = 0
while True:
    rounds += 1
    if s.check() != z3.sat:
        raise SystemExit('unsat')
    m = s.model()
    comps, adj = loops(m)
    print(f'round {rounds}: {len(comps)} loops ({time.time() - t0:.1f}s)', flush=True)
    if len(comps) == 1:
        break
    for comp in comps:
        crossing = [edge[frozenset((p, q))] for p in comp for _, q in neighbours(p) if q not in comp]
        s.add(z3.PbGe([(e, 1) for e in crossing], 2))

# Fill in the grid from the solution.
for r, c in cells:
    if grid[r][c] == '.':
        dirs = [d for d, q in neighbours((r, c)) if q in adj[(r, c)]]
        grid[r][c] = PIPE[frozenset(dirs)]

part2 = sum(TIMES[ch] * (r + 1 + 1000 * c)
            for r, row in enumerate(grid) for c, ch in enumerate(row) if ch in TIMES)
print('part2', part2)

# Uniqueness check: is there any other single-loop solution?
s.add(z3.Or([z3.Not(v) if z3.is_true(m.eval(v, model_completion=True)) else v for v in edge.values()]))
while True:
    if s.check() != z3.sat:
        print('unique: yes')
        break
    m2 = s.model()
    comps, _ = loops(m2)
    if len(comps) == 1:
        print('unique: NO, found another single loop')
        break
    for comp in comps:
        crossing = [edge[frozenset((p, q))] for p in comp for _, q in neighbours(p) if q not in comp]
        s.add(z3.PbGe([(e, 1) for e in crossing], 2))
print(f'total {time.time() - t0:.1f}s')
