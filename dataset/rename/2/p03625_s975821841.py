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
def gia_dem74(): return int(input())
def MAP(): return map(int, input().split())
def item_mang35(): return list(map(int, input().split()))
def tri_y39(n): return zip(*(MAP() for data_so66 in range(n)))
sys.setrecursionlimit(10 ** 9)
z_x90 = float('inf')
val_cot68 = 10 ** 9 + 7
import numpy as np

N = gia_dem74()
A = item_mang35()
A = Counter(A)
#print(A)

tu_gia73 = []
for cur_item23 in A:
	if 4 <= A[cur_item23]:
		tu_gia73.extend([cur_item23, cur_item23])
	elif 2 <= A[cur_item23]:
		tu_gia73.append(cur_item23)

#print(a)
tu_gia73.sort(reverse = True)

if len(tu_gia73) < 2:
	print(0)
else:
	print(tu_gia73[0]*tu_gia73[1])
