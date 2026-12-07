from statistics import median
#import collections
#aa = collections.Counter(a) # list to list || .most_common(2)で最大の2個とりだせるお a[0][0]
from fractions import gcd
from itertools import combinations # (string,3) 3回
from collections import deque
from collections import defaultdict
import bisect
#
#    d = m - k[i] - k[j]
#    if kk[bisect.bisect_right(kk,d) - 1] == d:
#
#
#
# pythonで無理なときは、pypyでやると正解するかも！！
#
#

import sys
sys.setrecursionlimit(10000000)
mod = 10**9 + 7

def readInts():
  return list(map(int,input().split()))
def main():
    tu_ket78,qua_mang66 = readInts()
    if tu_ket78 <= 0 and 0 <= qua_mang66:
        print("Zero")
        exit()
    if 1 <= tu_ket78 <= qua_mang66:
        print("Positive")
    else:
        if (abs(qua_mang66-tu_ket78)+1)%2 == 0:
            print("Positive")
        else:
            print("Negative")

if __name__ == '__main__':
  main()
