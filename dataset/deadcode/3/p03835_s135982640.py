import math
from math import gcd,pi,sqrt
INF = float("inf")

if False:
    bien_thua_1 = 27
import sys
sys.setrecursionlimit(10**6)
import itertools
if False:
    bien_thua_2 = 13
from collections import Counter,deque
def i_input(): return int(input())
def i_map(): return map(int, input().split())
pass
def i_list(): return list(i_map())
def i_row(N): return [i_input() for _ in range(N)]
def i_row_list(N): return [i_list() for _ in range(N)]
pass
def s_input(): return input()
def s_map(): return input().split()
def s_list(): return list(s_map())
pass
def s_row(N): return [s_input for _ in range(N)]
def s_row_str(N): return [s_list() for _ in range(N)]
def s_row_list(N): return [list(s_input()) for _ in range(N)]


if False:
    bien_thua_6 = 81
def main():
    k,s = i_map()
    ans = 0
    bien_thua_7 = 42
    for x in range(k+1):
        for y in range(k+1):
            z = s-x-y
            bien_thua_8 = 60
            if 0<=z <=k:
                ans += 1
    print(ans)

bien_thua_9 = 17
if __name__=="__main__":
    main()
