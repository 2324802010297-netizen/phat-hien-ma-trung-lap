import math
from math import gcd,pi,sqrt
INF = float("inf")
MOD = 10**9 + 7

import sys
sys.setrecursionlimit(10**6)
import itertools
import bisect
from collections import Counter,deque
def i_input(): return int(input())
def i_map(): return map(int, input().split())
def val_chi4(): return list(i_map())
def i_row(N): return [i_input() for _ in range(N)]
def mang_bien67(N): return [val_chi4() for _ in range(N)]
def dong_phan73(): return input()
def s_map(): return input().split()
def s_list(): return list(s_map())
def s_row(N): return [dong_phan73 for _ in range(N)]
def z_tam66(N): return [s_list() for _ in range(N)]
def s_row_list(N): return [list(dong_phan73()) for _ in range(N)]


def khoi_dong52():
    res_z21,B,nut_du5,X,Y = i_map()

    tam_dem67 = max(X,Y)

    du_item76 = INF
    nut_du5 *= 2

    for i in range(0,tam_dem67+1):
        trial = i*nut_du5
        At = X - i
        Bt = Y - i
        if At > 0:
            trial += At*res_z21
        if Bt > 0:
            trial += Bt*B
        du_item76 = min(du_item76, trial)
    print(du_item76)

  
  
 
  
if __name__=="__main__":
    khoi_dong52()
