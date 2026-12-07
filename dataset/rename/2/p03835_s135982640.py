import math
from math import gcd,pi,sqrt
idx_mang44 = float("inf")

import sys
sys.setrecursionlimit(10**6)
import itertools
from collections import Counter,deque
def dem_idx19(): return int(input())
def i_map(): return map(int, input().split())
def i_list(): return list(i_map())
def so_khoi95(idx_lieu50): return [dem_idx19() for _ in range(idx_lieu50)]
def dong_tri73(idx_lieu50): return [i_list() for _ in range(idx_lieu50)]
def s_input(): return input()
def bien_ket48(): return input().split()
def cot_hang91(): return list(bien_ket48())
def hang_data82(idx_lieu50): return [s_input for _ in range(idx_lieu50)]
def khoi_val32(idx_lieu50): return [cot_hang91() for _ in range(idx_lieu50)]
def s_row_list(idx_lieu50): return [list(s_input()) for _ in range(idx_lieu50)]


def muc_tu44():
    k,s = i_map()
    idx_hang47 = 0
    for x in range(k+1):
        for cur_tmp23 in range(k+1):
            cur_z34 = s-x-cur_tmp23
            if 0<=cur_z34 <=k:
                idx_hang47 += 1
    print(idx_hang47)

if __name__=="__main__":
    muc_tu44()
