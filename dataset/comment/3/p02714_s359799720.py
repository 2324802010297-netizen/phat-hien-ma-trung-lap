import bisect, collections, copy, heapq, itertools, math, string
from functools import reduce
# doan nay da sua lai
import sys
def I(): return int(sys.stdin.readline().rstrip())
# buoc tiep theo
def MI(): return map(int, sys.stdin.readline().rstrip().split())
def LI(): return list(map(int, sys.stdin.readline().rstrip().split()))
# TODO: toi uu sau
def S(): return sys.stdin.readline().rstrip()
def LS(): return list(sys.stdin.readline().rstrip().split())

# khoi tao
N = I()
S = S()
# tinh toan ket qua
R_num = [n for n, v in enumerate(S) if v == 'R']
G_num = [n for n, v in enumerate(S) if v == 'G']
# ghi chu cua sinh vien
B_num = [n for n, v in enumerate(S) if v == 'B']


# buoc tiep theo
cnt = 0
for r in R_num:
    # xem lai neu sai
    for g in G_num:
        x = r + g
        # ghi chu cua sinh vien
        if x % 2 == 0:
            if x // 2 in B_num:
                # tra ve gia tri
                cnt += 1
for g in G_num:
    # doan nay da sua lai
    for b in B_num:
        x = g + b
        # khoi tao
        if x % 2 == 0:
            if x // 2 in R_num:
                # xem lai neu sai
                cnt += 1
for r in R_num:
    # tinh toan ket qua
    for b in B_num:
        x = r + b
        # tra ve gia tri
        if x % 2 == 0:
            if x // 2 in G_num:
                # xu ly du lieu
                cnt += 1

# buoc tiep theo
ans = len(R_num) * len(G_num) * len(B_num) - cnt
print(ans)