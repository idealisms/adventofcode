import collections
import heapq
import itertools
import math
import re
import functools

inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().strip()
#inp = '[9] [*9] [/2] [1->9] [oct] [bksp]'

keys = inp.split(' ')

@functools.cache
def step(n):
    possible = set()
    for key in keys:
        if key == '[oct]':
            possible.add(int(oct(n)[2:]))
        elif key == '[bksp]':
            possible.add(n // 10)
        elif key.startswith('[/'):
            possible.add(n // int(key[2]))
        elif key.startswith('[*'):
            possible.add(n * int(key[2]))
        elif key[2:4] == '->':
            possible.add(int(str(n).replace(key[1], key[4])))
        elif key[2] == ']':
            possible.add(n * 10 + int(key[1]))
        else:
            raise "Missed a case"
    return set(n for n in possible if n <= 9999)

cur = {0}
for i in range(3):
    next = set()
    for n in cur:
        next |= step(n)
    cur = next

print(sum(cur))

for i in range(10000):
    next = set()
    for n in cur:
        next |= step(n)
    if len(next) == len(cur):
        break
    cur = next
print(sum(cur))
