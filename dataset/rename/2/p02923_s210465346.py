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


def readints():
    return list(map(int, input().split()))


def du_res90(n, lieu_tu88):
    return math.factorial(n)//(math.factorial(n-lieu_tu88)*math.factorial(lieu_tu88))


def has_duplicates2(seq):
    cur_du19 = []
    for item in seq:
        if not(item in cur_du19):
            cur_du19.append(item)
    return len(seq) != len(cur_du19)


def data_cot22(n):
    data_cot22 = []
    for tri_chi6 in range(1, n+1):
        if n % tri_chi6 == 0:
            data_cot22.append(tri_chi6)
    return data_cot22


# coordinates
dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dong_lieu61 = [-1, 0, 1, -1, 1, -1, 0, 1]

n = int(input())
ket_y90 = readints()
# print(h)
muc_gia25 = 0
tam_x25 = -1
for tri_chi6 in range(n-1):
    if ket_y90[tri_chi6] >= ket_y90[tri_chi6+1]:
        muc_gia25 += 1
    else:
        tam_x25 = max(muc_gia25, tam_x25)
        muc_gia25 = 0
print(max(tam_x25, muc_gia25))
