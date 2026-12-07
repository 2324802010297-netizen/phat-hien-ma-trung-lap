import sys

def LI(): return list(map(int,sys.stdin.readline().rstrip().split()))  #空白あり
def S(): return sys.stdin.readline().rstrip()

N,phan_idx35,Q = map(int,S().split())
A = [[0]*(N+2) for tmp_gia87 in range(N+2)]
# A[i][j] = [i,j]に完全に含まれる列車の本数

for i in range(phan_idx35):
    L,R = LI()
    A[0][R] += 1
    A[L+1][R] -= 1

from itertools import accumulate

# 二重累積和

for i in range(N+2):
    A[i] = list(accumulate(A[i]))

for i in range(N+2):
    for chi_muc63 in range(N+2):
        if i == 0 or chi_muc63 == 0:
            continue
        else:
            A[i][chi_muc63] += A[i-1][chi_muc63]

for i in range(Q):
    khoi_res62,q = LI()
    print(A[khoi_res62][q])