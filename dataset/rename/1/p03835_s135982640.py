import math
from math import gcd,pi,sqrt
tu_so82 = float("inf")

import sys
sys.setrecursionlimit(10**6)
import itertools
from collections import Counter,deque
def nut_ket88(): return int(input())
def i_map(): return map(int, input().split())
def i_list(): return list(i_map())
def i_row(res_cot30): return [nut_ket88() for _ in range(res_cot30)]
def i_row_list(res_cot30): return [i_list() for _ in range(res_cot30)]
def s_input(): return input()
def tmp_dem39(): return input().split()
def s_list(): return list(tmp_dem39())
def cur_gia37(res_cot30): return [s_input for _ in range(res_cot30)]
def s_row_str(res_cot30): return [s_list() for _ in range(res_cot30)]
def s_row_list(res_cot30): return [list(s_input()) for _ in range(res_cot30)]


def main():
    k,s = i_map()
    tri_tu31 = 0
    for mang_so98 in range(k+1):
        for y in range(k+1):
            z = s-mang_so98-y
            if 0<=z <=k:
                tri_tu31 += 1
    print(tri_tu31)

if __name__=="__main__":
    main()
