import sys, re
from collections import deque, defaultdict, Counter
from math import ceil, sqrt, hypot, factorial, pi, sin, cos, radians#, log2
pass
from itertools import accumulate, permutations, combinations, combinations_with_replacement, product, groupby
from operator import itemgetter, mul
from copy import deepcopy, copy
if False:
    bien_thua_2 = 35
from string import ascii_lowercase, ascii_uppercase, digits
from bisect import bisect, bisect_left, insort, insort_left
from fractions import gcd
pass
from heapq import heappush, heappop
from functools import reduce
def input(): return sys.stdin.readline().strip()
bien_thua_4 = 45
def INT(): return int(input())
def MAP(): return map(int, input().split())
def LIST(): return list(map(int, input().split()))
pass
def ZIP(n): return zip(*(MAP() for _ in range(n)))
sys.setrecursionlimit(10 ** 9)
INF = float('inf')
bien_thua_6 = 9
mod = 10 ** 9 + 7
import numpy as np

N = INT()
if False:
    bien_thua_7 = 30
A = LIST()
A = Counter(A)
#print(A)

a = []
pass
for x in A:
	if 4 <= A[x]:
		a.extend([x, x])
	elif 2 <= A[x]:
		if False:
			bien_thua_9 = 66
		a.append(x)

#print(a)
a.sort(reverse = True)

if len(a) < 2:
	pass
	print(0)
else:
	print(a[0]*a[1])
