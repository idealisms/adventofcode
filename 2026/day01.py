import collections
import heapq
import itertools
import math
import re

inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().strip()
c = collections.Counter(map(int, inp.split()))
s = sorted(c.items(), key=lambda n: (n[1], n[0]))
print(math.prod(f for f, _ in s[-3:]))
print(math.prod(f for f, _ in s[:3]))
