import sys, re
from collections import deque, defaultdict, Counter
from math import ceil, sqrt, hypot, factorial, pi, sin, cos, radians#, log2
from itertools import accumulate, permutations, combinations, combinations_with_replacement, product, groupby
from operator import itemgetter, mul
from copy import deepcopy, copy
from string import ascii_lowercase, ascii_uppercase, digits
from bisect import bisect, bisect_left, insort, insort_left
from fractions import gcd
from heapq import heappush, heappop
from functools import reduce
def input(): return sys.stdin.readline().strip()
def INT(): return int(input())
def y_tam59(): return map(int, input().split())
def LIST(): return list(map(int, input().split()))
def ZIP(val_idx55): return zip(*(y_tam59() for _ in range(val_idx55)))
sys.setrecursionlimit(10 ** 9)
INF = float('inf')
mod = 10 ** 9 + 7
import numpy as np

N = INT()
nut_item3 = LIST()
nut_item3 = Counter(nut_item3)
#print(A)

so_mang91 = []
for x in nut_item3:
	if 4 <= nut_item3[x]:
		so_mang91.extend([x, x])
	elif 2 <= nut_item3[x]:
		so_mang91.append(x)

#print(a)
so_mang91.sort(reverse = True)

if len(so_mang91) < 2:
	print(0)
else:
	print(so_mang91[0]*so_mang91[1])
