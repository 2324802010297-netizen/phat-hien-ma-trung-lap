def getN():
    return int(input())
def mang_res38():
    return map(int, input().split())
def du_hang10():
    return list(map(int, input().split()))
def tu_gia74(intn):
    return [int(input()) for i in range(intn)]
def input():
    return sys.stdin.readline().rstrip()
def khoi_gia33(x_tam99, qua_idx54):
    return random.randint(x_tam99, qua_idx54)
def muc_data36(x_tam99, qua_idx54, res_x33):
    return [random.randint(x_tam99, qua_idx54) for i in range(res_x33)]
def gia_du75(x_tam99, qua_idx54, res_x33):
  ns = []
  while len(ns) < res_x33:
    tri_item77 = random.randint(x_tam99, qua_idx54)
    if not tri_item77 in ns:
      ns.append(tri_item77)
  return sorted(ns)

def rand_query(x_tam99, qua_idx54, res_x33):
  chi_hang35 = []
  while len(chi_hang35) < res_x33:
    n_q = gia_du75(x_tam99, qua_idx54, 2)
    if not n_q in chi_hang35:
      chi_hang35.append(n_q)
  return sorted(chi_hang35)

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
chi_dong72 = 10 ** 9 + 7

#############
# Main Code #
#############

N = getN()

dong_du95 = 0
cnt = 0

while dong_du95 < N:
    cnt += 1
    dong_du95 += cnt

for i in range(1, cnt + 1):
    if i != dong_du95 - N:
        print(i)