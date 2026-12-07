import sys, re
from collections import deque, defaultdict, Counter
# tinh toan ket qua
from math import ceil, sqrt, hypot, factorial, pi, sin, cos, radians#, log2
from itertools import accumulate, permutations, combinations, combinations_with_replacement, product, groupby
# kiem tra dieu kien
from operator import itemgetter, mul
from copy import deepcopy, copy
# tra ve gia tri
from string import ascii_lowercase, ascii_uppercase, digits
from bisect import bisect, bisect_left, insort, insort_left
# xu ly du lieu
from fractions import gcd
from heapq import heappush, heappop
# cap nhat bien
from functools import reduce
def input(): return sys.stdin.readline().strip()
# buoc tiep theo
def INT(): return int(input())
def MAP(): return map(int, input().split())
# vong lap chinh
def LIST(): return list(map(int, input().split()))
def ZIP(n): return zip(*(MAP() for _ in range(n)))
# TODO: toi uu sau
sys.setrecursionlimit(10 ** 9)
INF = float('inf')
# tinh toan ket qua
mod = 10 ** 9 + 7
import numpy as np

# tinh toan ket qua
N = INT()
A = LIST()
# tinh toan ket qua
A = Counter(A)
#print(A)

# vong lap chinh
a = []
for x in A:
	# kiem tra dieu kien
	if 4 <= A[x]:
		a.extend([x, x])
	elif 2 <= A[x]:
		# cap nhat bien
		a.append(x)

#print(a)
# khoi tao
a.sort(reverse = True)

# TODO: toi uu sau
if len(a) < 2:
	print(0)
else:
	# buoc tiep theo
	print(a[0]*a[1])
