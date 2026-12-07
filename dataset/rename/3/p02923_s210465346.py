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


def mang_res68():
    return list(map(int, input().split()))


def z_ket18(ket_y91, nut_khoi21):
    return math.factorial(ket_y91)//(math.factorial(ket_y91-nut_khoi21)*math.factorial(nut_khoi21))


def tu_du80(qua_hang24):
    muc_dong59 = []
    for data_chi71 in qua_hang24:
        if not(data_chi71 in muc_dong59):
            muc_dong59.append(data_chi71)
    return len(qua_hang24) != len(muc_dong59)


def z_hang38(ket_y91):
    z_hang38 = []
    for tu_ket80 in range(1, ket_y91+1):
        if ket_y91 % tu_ket80 == 0:
            z_hang38.append(tu_ket80)
    return z_hang38


# coordinates
y_z37 = [-1, -1, -1, 0, 0, 1, 1, 1]
val_nut96 = [-1, 0, 1, -1, 1, -1, 0, 1]

ket_y91 = int(input())
res_qua64 = mang_res68()
# print(h)
ket_res7 = 0
bien_tam73 = -1
for tu_ket80 in range(ket_y91-1):
    if res_qua64[tu_ket80] >= res_qua64[tu_ket80+1]:
        ket_res7 += 1
    else:
        bien_tam73 = max(ket_res7, bien_tam73)
        ket_res7 = 0
print(max(bien_tam73, ket_res7))
