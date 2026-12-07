import math
from math import gcd,pi,sqrt
val_lieu23 = float("inf")
hang_ket13 = 10**9 + 7

import sys
sys.setrecursionlimit(10**6)
import itertools
import bisect
from collections import Counter,deque
def bien_item18(): return int(input())
def data_tu16(): return map(int, input().split())
def khoi_dong43(): return list(data_tu16())
def nut_z80(lieu_x15): return [bien_item18() for val_lieu31 in range(lieu_x15)]
def qua_hang38(lieu_x15): return [khoi_dong43() for val_lieu31 in range(lieu_x15)]
def tri_gia66(): return input()
def z_dem70(): return input().split()
def x_cur4(): return list(z_dem70())
def tu_val1(lieu_x15): return [tri_gia66 for val_lieu31 in range(lieu_x15)]
def tmp_x59(lieu_x15): return [x_cur4() for val_lieu31 in range(lieu_x15)]
def tam_val24(lieu_x15): return [list(tri_gia66()) for val_lieu31 in range(lieu_x15)]


def dong_tri27():
    item_tam82,data_dong8,chi_qua4,y_khoi52,tam_data38 = data_tu16()

    res_tri56 = max(y_khoi52,tam_data38)

    item_cot36 = val_lieu23
    chi_qua4 *= 2

    for bien_du91 in range(0,res_tri56+1):
        item_z20 = bien_du91*chi_qua4
        cot_ket18 = y_khoi52 - bien_du91
        mang_tmp59 = tam_data38 - bien_du91
        if cot_ket18 > 0:
            item_z20 += cot_ket18*item_tam82
        if mang_tmp59 > 0:
            item_z20 += mang_tmp59*data_dong8
        item_cot36 = min(item_cot36, item_z20)
    print(item_cot36)

  
  
 
  
if __name__=="__main__":
    dong_tri27()
