import collections
import functools
import heapq
import itertools
import math
import re
from z3 import Complex, Ints, Solver, sat

inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().rstrip('\n')
# inp = '''A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B'''

rules = collections.deque(inp.splitlines())
pts = {}

while len(rules):
    rule = rules.popleft()
    #print(len(rules), rule)
    if 'is at' in rule:
        name, coords_str = rule.split(' is at ')
        x, y = map(int, coords_str.split(','))
        pts[name] = complex(x, y)
    elif 'is between' in rule:
        mid_pt, pts_str = rule.split(' is between ')
        pt1, pt2 = pts_str.split(' and ')
        if pt1 in pts and pt2 in pts:
            pts[mid_pt] = (pts[pt1] + pts[pt2]) / 2
        elif pt1 in pts and mid_pt in pts:
            pts[pt2] = (pts[mid_pt] - pts[pt1]) + pts[mid_pt]
        elif pt2 in pts and mid_pt in pts:
            pts[pt1] = (pts[mid_pt] - pts[pt2]) + pts[mid_pt]
        else:
            #print(' ', pt1 in pts, pt2 in pts, mid_pt in pts)
            rules.append(rule)
    else:
        target, rest_str = rule.split(' is ')
        coord_str, src = rest_str.split(' from ')
        if src in pts:
            offset = complex(*map(int, coord_str.split(',')))
            pts[target] = pts[src] + offset
        elif target in pts:
            offset = complex(*map(int, coord_str.split(',')))
            pts[src] = pts[target] - offset
        else:
            #print(' ', target in pts, src in pts)
            rules.append(rule)
    if 'SHOVEL' in pts:
        print('part1', pts['SHOVEL'])
        break

solver = Solver()
names = {}
for rule in inp.splitlines():
    if 'is at' in rule:
        name, coords_str = rule.split(' is at ')
        x, y = map(int, coords_str.split(','))
        v = Complex(name)
        names[name] = v
        solver.add(names[name] == complex(x, y))
    elif 'is between' in rule:
        mid_pt, pts_str = rule.split(' is between ')
        pt1, pt2 = pts_str.split(' and ')
        if mid_pt not in names:
            v = Complex(mid_pt)
            names[mid_pt] = v
        if pt1 not in names:
            v = Complex(pt1)
            names[pt1] = v
        if pt2 not in names:
            v = Complex(pt2)
            names[pt2] = v
        solver.add((names[pt1] + names[pt2]) / 2 == names[mid_pt])
    else:
        target, rest_str = rule.split(' is ')
        coord_str, src = rest_str.split(' from ')
        offset = complex(*map(int, coord_str.split(',')))
        if target not in names:
            v = Complex(target)
            names[target] = v
        if src not in names:
            v = Complex(src)
            names[src] = v
        solver.add(names[target] == names[src] + offset)

        # pts[target] = pts[src] + offset
if solver.check() == sat:
    model = solver.model()
    print(model[names["X"]])
    