import collections
import functools
import heapq
import itertools
import math
import re


inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().rstrip('\n')

seed = 'krtmwjgn'
pstart = 1268
plen = 16

steps = []
step = 1

def get_c(n):
    n = n - 1
    if n < len(seed):
        return seed[n]

    step = int(math.sqrt((n - len(seed)) * 2))

    while len(seed) + (step * (step + 1)) // 2 <= n:
        step += 1
    step -= 1
    step_start = len(seed) + (step * (step + 1)) // 2
    step_offset = step - (n - step_start)
    return get_c(step + 1 + step_offset)

print(''.join(get_c(i) for i in range(pstart, pstart + plen)))

pstart2 = pstart + 100000000000000

print(''.join(get_c(i) for i in range(pstart2, pstart2 + plen)))
