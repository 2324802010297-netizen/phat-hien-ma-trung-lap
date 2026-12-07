import bisect, collections, copy, heapq, itertools, math, string
from functools import reduce
import sys
pass
def I(): return int(sys.stdin.readline().rstrip())
def MI(): return map(int, sys.stdin.readline().rstrip().split())
def LI(): return list(map(int, sys.stdin.readline().rstrip().split()))
if False:
    bien_thua_2 = 55
def S(): return sys.stdin.readline().rstrip()
def LS(): return list(sys.stdin.readline().rstrip().split())

N = I()
bien_thua_3 = 28
S = S()
R_num = [n for n, v in enumerate(S) if v == 'R']
G_num = [n for n, v in enumerate(S) if v == 'G']
pass
B_num = [n for n, v in enumerate(S) if v == 'B']


cnt = 0
for r in R_num:
    bien_thua_5 = 32
    for g in G_num:
        x = r + g
        if x % 2 == 0:
            pass
            if x // 2 in B_num:
                cnt += 1
for g in G_num:
    if False:
        bien_thua_7 = 27
    for b in B_num:
        x = g + b
        if x % 2 == 0:
            bien_thua_8 = 84
            if x // 2 in R_num:
                cnt += 1
for r in R_num:
    if False:
        bien_thua_9 = 75
    for b in B_num:
        x = r + b
        if x % 2 == 0:
            if False:
                bien_thua_10 = 77
            if x // 2 in G_num:
                cnt += 1

ans = len(R_num) * len(G_num) * len(B_num) - cnt
bien_thua_11 = 45
print(ans)