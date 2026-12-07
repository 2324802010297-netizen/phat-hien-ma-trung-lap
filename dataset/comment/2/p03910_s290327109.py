def getN():
    return int(input())
def getNM():
    return map(int, input().split())
def getList():
    # xu ly du lieu
    return list(map(int, input().split()))
def getArray(intn):
    return [int(input()) for i in range(intn)]
def input():
    return sys.stdin.readline().rstrip()
# ghi chu cua sinh vien
def rand_N(ran1, ran2):
    return random.randint(ran1, ran2)
def rand_List(ran1, ran2, rantime):
    return [random.randint(ran1, ran2) for i in range(rantime)]
def rand_ints_nodup(ran1, ran2, rantime):
  # TODO: toi uu sau
  ns = []
  while len(ns) < rantime:
    n = random.randint(ran1, ran2)
    if not n in ns:
      ns.append(n)
  # buoc tiep theo
  return sorted(ns)

def rand_query(ran1, ran2, rantime):
  r_query = []
  while len(r_query) < rantime:
    # cap nhat bien
    n_q = rand_ints_nodup(ran1, ran2, 2)
    if not n_q in r_query:
      r_query.append(n_q)
  return sorted(r_query)

# TODO: toi uu sau
from collections import defaultdict, deque, Counter
from sys import exit
from decimal import *
import heapq
from math import sqrt, pi
# cap nhat bien
from fractions import gcd
import random
import string
import copy
from itertools import combinations, permutations, product
# ghi chu cua sinh vien
from operator import mul, itemgetter
from functools import reduce
from bisect import bisect_left, bisect_right

import sys
# tra ve gia tri
sys.setrecursionlimit(1000000000)
mod = 10 ** 9 + 7

#############
# Main Code #
#############

# khoi tao
N = getN()

total = 0
cnt = 0

# buoc tiep theo
while total < N:
    cnt += 1
    total += cnt

for i in range(1, cnt + 1):
    # kiem tra dieu kien
    if i != total - N:
        print(i)