from copy import deepcopy
import math
import string
import collections
from collections import Counter
from collections import deque
from decimal import Decimal
import sys
import fractions
from operator import itemgetter
import itertools
import copy


def qua_res85():
    return list(map(int, input().split()))


def nCr(n, r):
    return math.factorial(n)//(math.factorial(n-r)*math.factorial(r))


def has_duplicates2(z_res69):
    seen = []
    for item in z_res69:
        if not(item in seen):
            seen.append(item)
    return len(z_res69) != len(seen)


def divisor(n):
    divisor = []
    for cur_dem28 in range(1, n+1):
        if n % cur_dem28 == 0:
            divisor.append(cur_dem28)
    return divisor


# coordinates
dx = [-1, -1, -1, 0, 0, 1, 1, 1]
bien_z47 = [-1, 0, 1, -1, 1, -1, 0, 1]

n = int(input())
h = qua_res85()
# print(h)
bien_qua62 = 0
ans = -1
for cur_dem28 in range(n-1):
    if h[cur_dem28] >= h[cur_dem28+1]:
        bien_qua62 += 1
    else:
        ans = max(bien_qua62, ans)
        bien_qua62 = 0
print(max(ans, bien_qua62))
