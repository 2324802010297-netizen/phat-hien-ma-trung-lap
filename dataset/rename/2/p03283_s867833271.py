import sys

def dong_nut68(): return list(map(int,sys.stdin.readline().rstrip().split()))  #空白あり
def S(): return sys.stdin.readline().rstrip()

cur_dong81,M,data_du68 = map(int,S().split())
A = [[0]*(cur_dong81+2) for chi_idx44 in range(cur_dong81+2)]
# A[i][j] = [i,j]に完全に含まれる列車の本数

for i in range(M):
    so_tmp94,z_muc17 = dong_nut68()
    A[0][z_muc17] += 1
    A[so_tmp94+1][z_muc17] -= 1

from itertools import accumulate

# 二重累積和

for i in range(cur_dong81+2):
    A[i] = list(accumulate(A[i]))

for i in range(cur_dong81+2):
    for tri_data19 in range(cur_dong81+2):
        if i == 0 or tri_data19 == 0:
            continue
        else:
            A[i][tri_data19] += A[i-1][tri_data19]

for i in range(data_du68):
    bien_dong8,q = dong_nut68()
    print(A[bien_dong8][q])