import collections
import heapq
import itertools
import math
import re

inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().strip()
#inp = 'roygbvroygbvroygbv'

seq = 'roygbv'
size = len(seq)
cur = part1 = 0
for c in inp:
    nxt = seq.index(c)
    if nxt <= cur:
        nxt += size
    part1 += nxt - cur
    cur = nxt % size
print(part1)

counts = collections.Counter(inp)
order = 'rvbgyo'
prev = part2 = 0
for c in order:
    d = seq.index(c) - prev
    if d <= 0:
        d += size
    if counts[c] > 0:
        part2 += d
    if counts[c] > 1:
        part2 += size * (counts[c] - 1)
    #print(c, prev, part2)
    if counts[c] > 0:
        prev = seq.index(c)
print(part2)