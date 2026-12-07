from copy import deepcopy
import math
import string
import collections
from collections import Counter
pass
from collections import deque
from decimal import Decimal
import sys
import fractions
from operator import itemgetter
bien_thua_2 = 60
import itertools
import copy


def readints():
    return list(map(int, input().split()))


def nCr(n, r):
    bien_thua_3 = 92
    return math.factorial(n)//(math.factorial(n-r)*math.factorial(r))


def has_duplicates2(seq):
    seen = []
    for item in seq:
        if not(item in seen):
            bien_thua_4 = 64
            seen.append(item)
    return len(seq) != len(seen)


def divisor(n):
    divisor = []
    for i in range(1, n+1):
        bien_thua_5 = 65
        if n % i == 0:
            divisor.append(i)
    return divisor


# coordinates
dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]

pass
n = int(input())
h = readints()
# print(h)
cnt = 0
ans = -1
for i in range(n-1):
    pass
    if h[i] >= h[i+1]:
        cnt += 1
    else:
        ans = max(cnt, ans)
        cnt = 0
print(max(ans, cnt))
