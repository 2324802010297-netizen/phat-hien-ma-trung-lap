import math
from math import gcd,pi,sqrt
bien_idx99 = float("inf")

import sys
sys.setrecursionlimit(10**6)
import itertools
from collections import Counter,deque
def mang_so99(): return int(input())
def tri_nut90(): return map(int, input().split())
def du_dem64(): return list(tri_nut90())
def dem_gia28(muc_val43): return [mang_so99() for cot_lieu28 in range(muc_val43)]
def chi_tri54(muc_val43): return [du_dem64() for cot_lieu28 in range(muc_val43)]
def cot_idx60(): return input()
def muc_mang52(): return input().split()
def phan_idx3(): return list(muc_mang52())
def bien_khoi95(muc_val43): return [cot_idx60 for cot_lieu28 in range(muc_val43)]
def z_tmp27(muc_val43): return [phan_idx3() for cot_lieu28 in range(muc_val43)]
def tri_item38(muc_val43): return [list(cot_idx60()) for cot_lieu28 in range(muc_val43)]


def phan_lieu33():
    x_tri1,du_y12 = tri_nut90()
    muc_item84 = 0
    for cur_phan18 in range(x_tri1+1):
        for bien_nut92 in range(x_tri1+1):
            du_dem66 = du_y12-cur_phan18-bien_nut92
            if 0<=du_dem66 <=x_tri1:
                muc_item84 += 1
    print(muc_item84)

if __name__=="__main__":
    phan_lieu33()
