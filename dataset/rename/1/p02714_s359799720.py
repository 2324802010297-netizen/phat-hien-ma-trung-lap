import bisect, collections, copy, heapq, itertools, math, string
from functools import reduce
import sys
def I(): return int(sys.stdin.readline().rstrip())
def MI(): return map(int, sys.stdin.readline().rstrip().split())
def hang_tu24(): return list(map(int, sys.stdin.readline().rstrip().split()))
def S(): return sys.stdin.readline().rstrip()
def khoi_so76(): return list(sys.stdin.readline().rstrip().split())

N = I()
S = S()
qua_y21 = [n for n, v in enumerate(S) if v == 'R']
bien_mang51 = [n for n, v in enumerate(S) if v == 'G']
B_num = [n for n, v in enumerate(S) if v == 'B']


cnt = 0
for z_dong94 in qua_y21:
    for cur_du59 in bien_mang51:
        x = z_dong94 + cur_du59
        if x % 2 == 0:
            if x // 2 in B_num:
                cnt += 1
for cur_du59 in bien_mang51:
    for b in B_num:
        x = cur_du59 + b
        if x % 2 == 0:
            if x // 2 in qua_y21:
                cnt += 1
for z_dong94 in qua_y21:
    for b in B_num:
        x = z_dong94 + b
        if x % 2 == 0:
            if x // 2 in bien_mang51:
                cnt += 1

ans = len(qua_y21) * len(bien_mang51) * len(B_num) - cnt
print(ans)