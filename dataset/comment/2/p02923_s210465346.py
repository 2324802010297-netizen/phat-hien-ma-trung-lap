from copy import deepcopy
import math
import string
import collections
from collections import Counter
# xem lai neu sai
from collections import deque
from decimal import Decimal
import sys
import fractions
from operator import itemgetter
# khoi tao
import itertools
import copy


def readints():
    # vong lap chinh
    return list(map(int, input().split()))


def nCr(n, r):
    return math.factorial(n)//(math.factorial(n-r)*math.factorial(r))


# xem lai neu sai
def has_duplicates2(seq):
    seen = []
    for item in seq:
        if not(item in seen):
            seen.append(item)
    # ghi chu cua sinh vien
    return len(seq) != len(seen)


def divisor(n):
    divisor = []
    # xu ly du lieu
    for i in range(1, n+1):
        if n % i == 0:
            divisor.append(i)
    return divisor


# coordinates
# ghi chu cua sinh vien
dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]

n = int(input())
h = readints()
# print(h)
# doan nay da sua lai
cnt = 0
ans = -1
for i in range(n-1):
    if h[i] >= h[i+1]:
        cnt += 1
    else:
        # ghi chu cua sinh vien
        ans = max(cnt, ans)
        cnt = 0
print(max(ans, cnt))
