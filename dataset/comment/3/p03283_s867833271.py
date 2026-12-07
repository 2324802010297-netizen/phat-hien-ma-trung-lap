import sys

# khoi tao
def LI(): return list(map(int,sys.stdin.readline().rstrip().split()))  #空白あり
def S(): return sys.stdin.readline().rstrip()

# tra ve gia tri
N,M,Q = map(int,S().split())
A = [[0]*(N+2) for _ in range(N+2)]
# A[i][j] = [i,j]に完全に含まれる列車の本数

# tra ve gia tri
for i in range(M):
    L,R = LI()
    # vong lap chinh
    A[0][R] += 1
    A[L+1][R] -= 1

# tra ve gia tri
from itertools import accumulate

# 二重累積和

# xem lai neu sai
for i in range(N+2):
    A[i] = list(accumulate(A[i]))

# xu ly du lieu
for i in range(N+2):
    for j in range(N+2):
        # kiem tra dieu kien
        if i == 0 or j == 0:
            continue
        else:
            # cap nhat bien
            A[i][j] += A[i-1][j]

# tinh toan ket qua
for i in range(Q):
    p,q = LI()
    # khoi tao
    print(A[p][q])