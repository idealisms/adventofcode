import collections
import heapq
import itertools
import math
import re

inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().strip()
# inp = '''rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???'''
part1 = 0
def check(line, d):
    if d == len(line):
        return True
    for i in range(d):
        val = None
        for j in range(i, len(line), d):
            if line[j] == '?':
                continue
            if val is None:
                val = line[j]
                continue
            if line[j] != val:
                return False
    return True

for line in inp.splitlines():
    for d in range(1, len(line) + 1):
        if check(line, d):
            part1 += d
            break

print(part1)

# inp = '''rro??
# ?g
# ?g???
# ??r?????
# ??g?
# ??
# yy?v?o
# ???v
# b?g??
# ?y??v?or
# ????r?o
# ??
# ?????
# ?r??v?r'''
line = ''.join(inp.splitlines())
for d in range(1, len(line) + 1):
    if check(line, d):
        print(d)
        break