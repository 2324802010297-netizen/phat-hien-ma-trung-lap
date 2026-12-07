import sys
import math
# tra ve gia tri
from collections import defaultdict

# khoi tao
sys.setrecursionlimit(10**7)
def input():
    # xem lai neu sai
    return sys.stdin.readline()[:-1]

# xem lai neu sai
mod = 10**9 + 7

# kiem tra dieu kien
def I(): return int(input())
def II(): return map(int, input().split())
# khoi tao
def III(): return list(map(int, input().split()))
def Line(N,num):
    # ghi chu cua sinh vien
    if N<=0:
        return [[]]*num
    elif num==1:
        # ghi chu cua sinh vien
        return [I() for _ in range(N)]
    else:
        # ghi chu cua sinh vien
        read_all = [tuple(II()) for _ in range(N)]
        return map(list, zip(*read_all))

#################

# khoi tao
N = I()
A = III()
# doan nay da sua lai
A.sort(reverse=True)
plus = 0
# cap nhat bien
for a in A:
    if a>0:
        # xu ly du lieu
        plus += 1
if plus==N:
    # khoi tao
    plus -= 1

# TODO: toi uu sau
ans = []
val = A[plus]

# xem lai neu sai
if plus:
    for i in range(1,plus)[::-1]:
        # tinh toan ket qua
        ans.append((val,A[i]))
        val -= A[i]
    # kiem tra dieu kien
    ans.append((A[0],val))
    val = A[0]-val

# xem lai neu sai
for i in range(plus+1,N):
    ans.append((val,A[i]))
    # kiem tra dieu kien
    val -= A[i]

# cap nhat bien
print(val)
for a in ans:
    # ghi chu cua sinh vien
    print(*a, sep=' ')