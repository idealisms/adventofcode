import collections
import functools
import heapq
import itertools
import math
import operator
import re


inp = open(re.search(r"day\d\d", __file__)[0] + 'input.txt').read().rstrip('\n')
# inp = '''acc = acc + 48 if acc < 460
# acc = 1538 - acc
# acc = 2109 - acc if acc > 1055
# acc = acc + 513
# acc = acc + -8 if acc > 1554
# acc = 3937 - acc
# acc = 4773 - acc if acc > 2385
# acc = acc + 1 if acc > 2380
# acc = 4765 - acc if acc < 2382
# acc = acc + -1 if acc < 2384
# acc = 4769 - acc if acc < 2385
# acc = acc + -359'''

acc = 2026
cond_rules = 0
for line in inp.splitlines():
    line = line[6:]
    op_str, cond_str = line, ''
    if 'if' in line:
        op_str, cond_str = line.split(' if ')
    if cond_str:
        cond_rules += 1
        cond_val = int(cond_str.split(' ')[-1])
        if cond_str[4] == '<' and acc >= cond_val:
            continue
        if cond_str[4] == '>' and acc <= cond_val:
            continue
    if op_str[0] == 'a':
        acc += int(op_str.split(' ')[-1])
    else:
        acc = int(op_str.split(' ')[0]) - acc
print(acc)
# print(cond_rules)
class Interval:
    def __init__(self, start, size):
        self.start = start
        self.size = size

    def __repr__(self):
        return f"Interval({self.start}, {self.size})"

    def copy(self):
        return Interval(self.start, self.size)

    def sub(self, n):
        self.start -= n

    def val_minus(self, n):
        self.start = n - (self.start + self.size - 1)

    def get_interval_gte(self, n):
        if n < self.start:
            return Interval(self.start, self.size)
        if self.start + self.size - n <= 0:
            return None
        return Interval(n, self.start + self.size - n)

    def get_interval_lte(self, n):
        if n < self.start:
            return None
        if self.start + self.size - n <= 0:
            return Interval(self.start, self.size)
        return Interval(self.start, n - self.start + 1)

SUB, VAL_MINUS = 0, 1

values = [Interval(2026, 1)]
for line in reversed(inp.splitlines()):
    line = line[6:]
    op_str, cond_str = line, ''
    if 'if' in line:
        op_str, cond_str = line.split(' if ')

    op = SUB if op_str[0] == 'a' else VAL_MINUS
    op_val = int(op_str.split(' ')[0 if op == VAL_MINUS else -1])
    print(line, 'SUB' if op == SUB else 'VAL_MINUS', op_val)

    if not cond_str:
        if op == SUB:
            for v in values:
                v.sub(op_val)
        else:
            for v in values:
                v.val_minus(op_val)
    else:
        new_vals = []
        cond_val = int(cond_str.split(' ')[-1])
        if cond_str[4] == '<':
            for v in values:
                #print('start <', v)
                nv = v.get_interval_gte(cond_val)
                #print(f' >={cond_val}', nv)
                if nv:
                    new_vals.append(nv)
                nv = v.copy()
                if op == SUB:
                    nv.sub(op_val)
                else:
                    nv.val_minus(op_val)
                #print('nv', nv)
                nv = nv.get_interval_lte(cond_val - 1)
                #print(f'nv<={cond_val - 1}', nv)
                if nv:
                    new_vals.append(nv)
        elif cond_str[4] == '>':
            for v in values:
                nv = v.get_interval_lte(cond_val)
                if nv:
                    new_vals.append(nv)
                nv = v.copy()
                if op == SUB:
                    nv.sub(op_val)
                else:
                    nv.val_minus(op_val)
                nv = nv.get_interval_gte(cond_val + 1)
                if nv:
                    new_vals.append(nv)
        new_vals.sort(key=operator.attrgetter('start'))
        values = []
        for nv in new_vals:
            if not values:
                values.append(nv)
                continue
            tv = values[-1]
            if nv.start <= tv.start + tv.size:
                tv.size = nv.start + nv.size - tv.start
            else:
                values.append(nv)
    print(line, len(values))
    #print(values, '\n')
print(sum(v.size for v in values))
