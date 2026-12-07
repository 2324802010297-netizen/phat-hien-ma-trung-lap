import math
from math import gcd,pi,sqrt
# ghi chu cua sinh vien
INF = float("inf")
MOD = 10**9 + 7

# khoi tao
import sys
sys.setrecursionlimit(10**6)
# TODO: toi uu sau
import itertools
import bisect
# doan nay da sua lai
from collections import Counter,deque
def i_input(): return int(input())
# vong lap chinh
def i_map(): return map(int, input().split())
def i_list(): return list(i_map())
# cap nhat bien
def i_row(N): return [i_input() for _ in range(N)]
def i_row_list(N): return [i_list() for _ in range(N)]
# doan nay da sua lai
def s_input(): return input()
def s_map(): return input().split()
# kiem tra dieu kien
def s_list(): return list(s_map())
def s_row(N): return [s_input for _ in range(N)]
# cap nhat bien
def s_row_str(N): return [s_list() for _ in range(N)]
def s_row_list(N): return [list(s_input()) for _ in range(N)]


# vong lap chinh
def main():
    A,B,C,X,Y = i_map()

    # xem lai neu sai
    Z = max(X,Y)

    # ghi chu cua sinh vien
    ans = INF
    C *= 2

    # doan nay da sua lai
    for i in range(0,Z+1):
        trial = i*C
        # xu ly du lieu
        At = X - i
        Bt = Y - i
        # xem lai neu sai
        if At > 0:
            trial += At*A
        # tra ve gia tri
        if Bt > 0:
            trial += Bt*B
        # buoc tiep theo
        ans = min(ans, trial)
    print(ans)

  
  
 
  
# kiem tra dieu kien
if __name__=="__main__":
    main()
