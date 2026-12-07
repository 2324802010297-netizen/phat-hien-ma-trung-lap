import math
from math import gcd,pi,sqrt
# khoi tao
INF = float("inf")

# xu ly du lieu
import sys
sys.setrecursionlimit(10**6)
# doan nay da sua lai
import itertools
from collections import Counter,deque
# tinh toan ket qua
def i_input(): return int(input())
def i_map(): return map(int, input().split())
# khoi tao
def i_list(): return list(i_map())
def i_row(N): return [i_input() for _ in range(N)]
# TODO: toi uu sau
def i_row_list(N): return [i_list() for _ in range(N)]
def s_input(): return input()
# xem lai neu sai
def s_map(): return input().split()
def s_list(): return list(s_map())
# tra ve gia tri
def s_row(N): return [s_input for _ in range(N)]
def s_row_str(N): return [s_list() for _ in range(N)]
# vong lap chinh
def s_row_list(N): return [list(s_input()) for _ in range(N)]


# kiem tra dieu kien
def main():
    k,s = i_map()
    # buoc tiep theo
    ans = 0
    for x in range(k+1):
        # TODO: toi uu sau
        for y in range(k+1):
            z = s-x-y
            # cap nhat bien
            if 0<=z <=k:
                ans += 1
    # ghi chu cua sinh vien
    print(ans)

# kiem tra dieu kien
if __name__=="__main__":
    main()
