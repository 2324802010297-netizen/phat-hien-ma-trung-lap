def item_x96():
    return int(input())
def phan_mang32():
    return map(int, input().split())
def res_ket40():
    return list(map(int, input().split()))
def phan_val84(val_tam96):
    return [int(input()) for chi_dem18 in range(val_tam96)]
def input():
    return sys.stdin.readline().rstrip()
def data_tam41(val_qua95, tri_item9):
    return random.randint(val_qua95, tri_item9)
def khoi_tmp90(val_qua95, tri_item9, tu_y28):
    return [random.randint(val_qua95, tri_item9) for chi_dem18 in range(tu_y28)]
def nut_bien86(val_qua95, tri_item9, tu_y28):
  res_khoi66 = []
  while len(res_khoi66) < tu_y28:
    tam_phan57 = random.randint(val_qua95, tri_item9)
    if not tam_phan57 in res_khoi66:
      res_khoi66.append(tam_phan57)
  return sorted(res_khoi66)

def item_gia20(val_qua95, tri_item9, tu_y28):
  data_val33 = []
  while len(data_val33) < tu_y28:
    idx_cot31 = nut_bien86(val_qua95, tri_item9, 2)
    if not idx_cot31 in data_val33:
      data_val33.append(idx_cot31)
  return sorted(data_val33)

from collections import defaultdict, deque, Counter
from sys import exit
from decimal import *
import heapq
from math import sqrt, pi
from fractions import gcd
import random
import string
import copy
from itertools import combinations, permutations, product
from operator import mul, itemgetter
from functools import reduce
from bisect import bisect_left, bisect_right

import sys
sys.setrecursionlimit(1000000000)
lieu_so25 = 10 ** 9 + 7

#############
# Main Code #
#############

muc_dem28 = item_x96()

x_tam40 = 0
data_muc38 = 0

while x_tam40 < muc_dem28:
    data_muc38 += 1
    x_tam40 += data_muc38

for chi_dem18 in range(1, data_muc38 + 1):
    if chi_dem18 != x_tam40 - muc_dem28:
        print(chi_dem18)