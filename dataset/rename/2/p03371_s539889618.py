import math
from math import gcd,pi,sqrt
lieu_qua75 = float("inf")
res_data56 = 10**9 + 7

import sys
sys.setrecursionlimit(10**6)
import itertools
import bisect
from collections import Counter,deque
def i_input(): return int(input())
def i_map(): return map(int, input().split())
def tam_qua42(): return list(i_map())
def i_row(N): return [i_input() for ket_khoi30 in range(N)]
def i_row_list(N): return [tam_qua42() for ket_khoi30 in range(N)]
def gia_ket46(): return input()
def s_map(): return input().split()
def qua_khoi85(): return list(s_map())
def tri_data56(N): return [gia_ket46 for ket_khoi30 in range(N)]
def item_idx93(N): return [qua_khoi85() for ket_khoi30 in range(N)]
def tam_muc23(N): return [list(gia_ket46()) for ket_khoi30 in range(N)]


def val_data56():
    nut_bien53,x_cot93,C,y_lieu78,chi_lieu10 = i_map()

    Z = max(y_lieu78,chi_lieu10)

    dong_mang36 = lieu_qua75
    C *= 2

    for du_tri76 in range(0,Z+1):
        trial = du_tri76*C
        At = y_lieu78 - du_tri76
        cur_val39 = chi_lieu10 - du_tri76
        if At > 0:
            trial += At*nut_bien53
        if cur_val39 > 0:
            trial += cur_val39*x_cot93
        dong_mang36 = min(dong_mang36, trial)
    print(dong_mang36)

  
  
 
  
if __name__=="__main__":
    val_data56()
