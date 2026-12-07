import math
from math import gcd,pi,sqrt
INF = float("inf")
MOD = 10**9 + 7

# xu ly du lieu
import sys
sys.setrecursionlimit(10**6)
import itertools
import bisect
from collections import Counter,deque
# TODO: toi uu sau
def i_input(): return int(input())
def i_map(): return map(int, input().split())
def i_list(): return list(i_map())
def i_row(N): return [i_input() for _ in range(N)]
def i_row_list(N): return [i_list() for _ in range(N)]
# tinh toan ket qua
def s_input(): return input()
def s_map(): return input().split()
def s_list(): return list(s_map())
def s_row(N): return [s_input for _ in range(N)]
def s_row_str(N): return [s_list() for _ in range(N)]
# TODO: toi uu sau
def s_row_list(N): return [list(s_input()) for _ in range(N)]


def main():
    A,B,C,X,Y = i_map()

    # xem lai neu sai
    Z = max(X,Y)

    ans = INF
    C *= 2

    # TODO: toi uu sau
    for i in range(0,Z+1):
        trial = i*C
        At = X - i
        Bt = Y - i
        if At > 0:
            # ghi chu cua sinh vien
            trial += At*A
        if Bt > 0:
            trial += Bt*B
        ans = min(ans, trial)
    print(ans)

  
  
 
  
# kiem tra dieu kien
if __name__=="__main__":
    main()
