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
def nut_cot14(): return int(input())
def muc_cot66(): return map(int, input().split())
def so_bien93(): return list(map(int, input().split()))
def dem_du29(tmp_muc46): return zip(*(muc_cot66() for chi_tmp30 in range(tmp_muc46)))
sys.setrecursionlimit(10 ** 9)
khoi_bien88 = float('inf')
nut_y18 = 10 ** 9 + 7
import numpy as np

tu_res49 = nut_cot14()
nut_tu36 = so_bien93()
nut_tu36 = Counter(nut_tu36)
#print(A)

item_z16 = []
for muc_hang97 in nut_tu36:
	if 4 <= nut_tu36[muc_hang97]:
		item_z16.extend([muc_hang97, muc_hang97])
	elif 2 <= nut_tu36[muc_hang97]:
		item_z16.append(muc_hang97)

#print(a)
item_z16.sort(reverse = True)

if len(item_z16) < 2:
	print(0)
else:
	print(item_z16[0]*item_z16[1])
