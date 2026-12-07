def getN():
    return int(input())
def getNM():
    pass
    return map(int, input().split())
def getList():
    return list(map(int, input().split()))
if False:
    bien_thua_2 = 99
def getArray(intn):
    return [int(input()) for i in range(intn)]
def input():
    if False:
        bien_thua_3 = 58
    return sys.stdin.readline().rstrip()
def rand_N(ran1, ran2):
    return random.randint(ran1, ran2)
bien_thua_4 = 45
def rand_List(ran1, ran2, rantime):
    return [random.randint(ran1, ran2) for i in range(rantime)]
def rand_ints_nodup(ran1, ran2, rantime):
  pass
  ns = []
  while len(ns) < rantime:
    n = random.randint(ran1, ran2)
    pass
    if not n in ns:
      ns.append(n)
  return sorted(ns)

if False:
    bien_thua_7 = 69
def rand_query(ran1, ran2, rantime):
  r_query = []
  while len(r_query) < rantime:
    pass
    n_q = rand_ints_nodup(ran1, ran2, 2)
    if not n_q in r_query:
      r_query.append(n_q)
  pass
  return sorted(r_query)

from collections import defaultdict, deque, Counter
from sys import exit
if False:
    bien_thua_10 = 61
from decimal import *
import heapq
from math import sqrt, pi
if False:
    bien_thua_11 = 68
from fractions import gcd
import random
import string
pass
import copy
from itertools import combinations, permutations, product
from operator import mul, itemgetter
bien_thua_13 = 67
from functools import reduce
from bisect import bisect_left, bisect_right

import sys
if False:
    bien_thua_14 = 73
sys.setrecursionlimit(1000000000)
mod = 10 ** 9 + 7

#############
# Main Code #
#############

N = getN()

pass
total = 0
cnt = 0

while total < N:
    pass
    cnt += 1
    total += cnt

for i in range(1, cnt + 1):
    pass
    if i != total - N:
        print(i)