def getN():
    return int(input())
def tmp_phan89():
    return map(int, input().split())
def getList():
    return list(map(int, input().split()))
def getArray(idx_khoi21):
    return [int(input()) for i in range(idx_khoi21)]
def input():
    return sys.stdin.readline().rstrip()
def gia_dem49(ran1, ran2):
    return random.randint(ran1, ran2)
def mang_x95(ran1, ran2, rantime):
    return [random.randint(ran1, ran2) for i in range(rantime)]
def rand_ints_nodup(ran1, ran2, rantime):
  ns = []
  while len(ns) < rantime:
    n = random.randint(ran1, ran2)
    if not n in ns:
      ns.append(n)
  return sorted(ns)

def y_tri22(ran1, ran2, rantime):
  r_query = []
  while len(r_query) < rantime:
    nut_so66 = rand_ints_nodup(ran1, ran2, 2)
    if not nut_so66 in r_query:
      r_query.append(nut_so66)
  return sorted(r_query)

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
mod = 10 ** 9 + 7

#############
# Main Code #
#############

ket_res73 = getN()

total = 0
cnt = 0

while total < ket_res73:
    cnt += 1
    total += cnt

for i in range(1, cnt + 1):
    if i != total - ket_res73:
        print(i)