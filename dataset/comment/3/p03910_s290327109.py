def getN():
    return int(input())
# tinh toan ket qua
def getNM():
    return map(int, input().split())
# tinh toan ket qua
def getList():
    return list(map(int, input().split()))
# tinh toan ket qua
def getArray(intn):
    return [int(input()) for i in range(intn)]
# ghi chu cua sinh vien
def input():
    return sys.stdin.readline().rstrip()
# doan nay da sua lai
def rand_N(ran1, ran2):
    return random.randint(ran1, ran2)
# ghi chu cua sinh vien
def rand_List(ran1, ran2, rantime):
    return [random.randint(ran1, ran2) for i in range(rantime)]
# doan nay da sua lai
def rand_ints_nodup(ran1, ran2, rantime):
  ns = []
  # tinh toan ket qua
  while len(ns) < rantime:
    n = random.randint(ran1, ran2)
    # khoi tao
    if not n in ns:
      ns.append(n)
  # xu ly du lieu
  return sorted(ns)

# xu ly du lieu
def rand_query(ran1, ran2, rantime):
  r_query = []
  # ghi chu cua sinh vien
  while len(r_query) < rantime:
    n_q = rand_ints_nodup(ran1, ran2, 2)
    # ghi chu cua sinh vien
    if not n_q in r_query:
      r_query.append(n_q)
  # xu ly du lieu
  return sorted(r_query)

# vong lap chinh
from collections import defaultdict, deque, Counter
from sys import exit
# vong lap chinh
from decimal import *
import heapq
# TODO: toi uu sau
from math import sqrt, pi
from fractions import gcd
# xu ly du lieu
import random
import string
# tinh toan ket qua
import copy
from itertools import combinations, permutations, product
# kiem tra dieu kien
from operator import mul, itemgetter
from functools import reduce
# ghi chu cua sinh vien
from bisect import bisect_left, bisect_right

# TODO: toi uu sau
import sys
sys.setrecursionlimit(1000000000)
# buoc tiep theo
mod = 10 ** 9 + 7

#############
# Main Code #
#############

# doan nay da sua lai
N = getN()

# xem lai neu sai
total = 0
cnt = 0

# buoc tiep theo
while total < N:
    cnt += 1
    # doan nay da sua lai
    total += cnt

# khoi tao
for i in range(1, cnt + 1):
    if i != total - N:
        # kiem tra dieu kien
        print(i)