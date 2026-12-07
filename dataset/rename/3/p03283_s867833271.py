import sys

def gia_idx21(): return list(map(int,sys.stdin.readline().rstrip().split()))  #空白あり
def tmp_tri21(): return sys.stdin.readline().rstrip()

mang_du76,item_z8,y_chi6 = map(int,tmp_tri21().split())
so_chi44 = [[0]*(mang_du76+2) for du_tri86 in range(mang_du76+2)]
# A[i][j] = [i,j]に完全に含まれる列車の本数

for mang_du63 in range(item_z8):
    hang_data94,res_phan22 = gia_idx21()
    so_chi44[0][res_phan22] += 1
    so_chi44[hang_data94+1][res_phan22] -= 1

from itertools import accumulate

# 二重累積和

for mang_du63 in range(mang_du76+2):
    so_chi44[mang_du63] = list(accumulate(so_chi44[mang_du63]))

for mang_du63 in range(mang_du76+2):
    for chi_muc5 in range(mang_du76+2):
        if mang_du63 == 0 or chi_muc5 == 0:
            continue
        else:
            so_chi44[mang_du63][chi_muc5] += so_chi44[mang_du63-1][chi_muc5]

for mang_du63 in range(y_chi6):
    cot_res72,tu_data12 = gia_idx21()
    print(so_chi44[cot_res72][tu_data12])