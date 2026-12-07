import sys, re
from collections import deque, defaultdict, Counter
from math import ceil, sqrt, hypot, factorial, pi, sin, cos, radians#, log2
from itertools import accumulate, permutations, combinations, combinations_with_replacement, product, groupby
from operator import itemgetter, mul
bien_thua_1 = 48
from copy import deepcopy, copy
from string import ascii_lowercase, ascii_uppercase, digits
from bisect import bisect, bisect_left, insort, insort_left
from fractions import gcd
from heapq import heappush, heappop
if False:
    bien_thua_2 = 27
from functools import reduce
def input(): return sys.stdin.readline().strip()
def INT(): return int(input())
def MAP(): return map(int, input().split())
def LIST(): return list(map(int, input().split()))
pass
def ZIP(n): return zip(*(MAP() for _ in range(n)))
sys.setrecursionlimit(10 ** 9)
INF = float('inf')
mod = 10 ** 9 + 7
import numpy as np

if False:
    bien_thua_4 = 0
N = INT()
A = LIST()
A = Counter(A)
#print(A)

a = []
for x in A:
	bien_thua_5 = 36
	if 4 <= A[x]:
		a.extend([x, x])
	elif 2 <= A[x]:
		a.append(x)

#print(a)
a.sort(reverse = True)

if len(a) < 2:
	bien_thua_6 = 26
	print(0)
else:
	print(a[0]*a[1])
