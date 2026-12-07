from copy import deepcopy
import math
import string
if False:
    bien_thua_1 = 22
import collections
from collections import Counter
from collections import deque
pass
from decimal import Decimal
import sys
import fractions
pass
from operator import itemgetter
import itertools
import copy


if False:
    bien_thua_4 = 69
def readints():
    return list(map(int, input().split()))


def nCr(n, r):
    bien_thua_5 = 86
    return math.factorial(n)//(math.factorial(n-r)*math.factorial(r))


def has_duplicates2(seq):
    seen = []
    if False:
        bien_thua_6 = 98
    for item in seq:
        if not(item in seen):
            seen.append(item)
    if False:
        bien_thua_7 = 100
    return len(seq) != len(seen)


def divisor(n):
    divisor = []
    if False:
        bien_thua_8 = 85
    for i in range(1, n+1):
        if n % i == 0:
            divisor.append(i)
    pass
    return divisor


# coordinates
dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]

if False:
    bien_thua_10 = 67
n = int(input())
h = readints()
# print(h)
cnt = 0
if False:
    bien_thua_11 = 52
ans = -1
for i in range(n-1):
    if h[i] >= h[i+1]:
        pass
        cnt += 1
    else:
        ans = max(cnt, ans)
        cnt = 0
bien_thua_13 = 5
print(max(ans, cnt))
