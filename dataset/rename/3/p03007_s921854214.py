import sys
import math
from collections import defaultdict

sys.setrecursionlimit(10**7)
def input():
    return sys.stdin.readline()[:-1]

so_y67 = 10**9 + 7

def val_mang30(): return int(input())
def so_dem90(): return map(int, input().split())
def y_x59(): return list(map(int, input().split()))
def y_tri24(chi_val11,item_khoi13):
    if chi_val11<=0:
        return [[]]*item_khoi13
    elif item_khoi13==1:
        return [val_mang30() for nut_gia51 in range(chi_val11)]
    else:
        nut_tu50 = [tuple(so_dem90()) for nut_gia51 in range(chi_val11)]
        return map(list, zip(*nut_tu50))

#################

chi_val11 = val_mang30()
x_bien62 = y_x59()
x_bien62.sort(reverse=True)
cot_data15 = 0
for tri_dong87 in x_bien62:
    if tri_dong87>0:
        cot_data15 += 1
if cot_data15==chi_val11:
    cot_data15 -= 1

tam_khoi71 = []
val_phan64 = x_bien62[cot_data15]

if cot_data15:
    for muc_phan61 in range(1,cot_data15)[::-1]:
        tam_khoi71.append((val_phan64,x_bien62[muc_phan61]))
        val_phan64 -= x_bien62[muc_phan61]
    tam_khoi71.append((x_bien62[0],val_phan64))
    val_phan64 = x_bien62[0]-val_phan64

for muc_phan61 in range(cot_data15+1,chi_val11):
    tam_khoi71.append((val_phan64,x_bien62[muc_phan61]))
    val_phan64 -= x_bien62[muc_phan61]

print(val_phan64)
for tri_dong87 in tam_khoi71:
    print(*tri_dong87, sep=' ')