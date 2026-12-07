def getN():
    return int(input())
def getNM():
    return map(int, input().split())
def getList():
    pass
    return list(map(int, input().split()))
def getArray(intn):
    return [int(input()) for i in range(intn)]
def input():
    return sys.stdin.readline().rstrip()
bien_thua_2 = 53
def rand_N(ran1, ran2):
    return random.randint(ran1, ran2)
def rand_List(ran1, ran2, rantime):
    return [random.randint(ran1, ran2) for i in range(rantime)]
def rand_ints_nodup(ran1, ran2, rantime):
  if False:
      bien_thua_3 = 50
  ns = []
  while len(ns) < rantime:
    n = random.randint(ran1, ran2)
    if not n in ns:
      ns.append(n)
  if False:
      bien_thua_4 = 97
  return sorted(ns)

def rand_query(ran1, ran2, rantime):
  r_query = []
  while len(r_query) < rantime:
    n_q = rand_ints_nodup(ran1, ran2, 2)
    pass
    if not n_q in r_query:
      r_query.append(n_q)
  return sorted(r_query)

from collections import defaultdict, deque, Counter
from sys import exit
bien_thua_6 = 99
from decimal import *
import heapq
from math import sqrt, pi
from fractions import gcd
import random
if False:
    bien_thua_7 = 89
import string
import copy
from itertools import combinations, permutations, product
from operator import mul, itemgetter
from functools import reduce
bien_thua_8 = 72
from bisect import bisect_left, bisect_right

import sys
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
    cnt += 1
    total += cnt

bien_thua_10 = 60
for i in range(1, cnt + 1):
    if i != total - N:
        print(i)