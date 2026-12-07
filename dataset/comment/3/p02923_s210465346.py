from copy import deepcopy
import math
# cap nhat bien
import string
import collections
# khoi tao
from collections import Counter
from collections import deque
# ghi chu cua sinh vien
from decimal import Decimal
import sys
# xem lai neu sai
import fractions
from operator import itemgetter
# xu ly du lieu
import itertools
import copy


# khoi tao
def readints():
    return list(map(int, input().split()))


# TODO: toi uu sau
def nCr(n, r):
    return math.factorial(n)//(math.factorial(n-r)*math.factorial(r))


# ghi chu cua sinh vien
def has_duplicates2(seq):
    seen = []
    # tra ve gia tri
    for item in seq:
        if not(item in seen):
            # kiem tra dieu kien
            seen.append(item)
    return len(seq) != len(seen)


# kiem tra dieu kien
def divisor(n):
    divisor = []
    # tinh toan ket qua
    for i in range(1, n+1):
        if n % i == 0:
            # khoi tao
            divisor.append(i)
    return divisor


# coordinates
# TODO: toi uu sau
dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]

# tinh toan ket qua
n = int(input())
h = readints()
# print(h)
# vong lap chinh
cnt = 0
ans = -1
# khoi tao
for i in range(n-1):
    if h[i] >= h[i+1]:
        # ghi chu cua sinh vien
        cnt += 1
    else:
        # TODO: toi uu sau
        ans = max(cnt, ans)
        cnt = 0
# tinh toan ket qua
print(max(ans, cnt))
