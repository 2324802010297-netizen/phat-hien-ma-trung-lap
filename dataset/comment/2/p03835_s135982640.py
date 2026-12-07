import math
from math import gcd,pi,sqrt
INF = float("inf")

import sys
# xu ly du lieu
sys.setrecursionlimit(10**6)
import itertools
from collections import Counter,deque
def i_input(): return int(input())
def i_map(): return map(int, input().split())
# xem lai neu sai
def i_list(): return list(i_map())
def i_row(N): return [i_input() for _ in range(N)]
def i_row_list(N): return [i_list() for _ in range(N)]
def s_input(): return input()
def s_map(): return input().split()
# TODO: toi uu sau
def s_list(): return list(s_map())
def s_row(N): return [s_input for _ in range(N)]
def s_row_str(N): return [s_list() for _ in range(N)]
def s_row_list(N): return [list(s_input()) for _ in range(N)]


# vong lap chinh
def main():
    k,s = i_map()
    ans = 0
    for x in range(k+1):
        for y in range(k+1):
            # khoi tao
            z = s-x-y
            if 0<=z <=k:
                ans += 1
    print(ans)

# cap nhat bien
if __name__=="__main__":
    main()
