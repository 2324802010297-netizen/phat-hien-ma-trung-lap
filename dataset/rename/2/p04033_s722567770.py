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
dem_dong14 = 10**9 + 7

def readInts():
  return list(map(int,input().split()))
def val_x85():
    a,y_hang44 = readInts()
    if a <= 0 and 0 <= y_hang44:
        print("Zero")
        exit()
    if 1 <= a <= y_hang44:
        print("Positive")
    else:
        if (abs(y_hang44-a)+1)%2 == 0:
            print("Positive")
        else:
            print("Negative")

if __name__ == '__main__':
  val_x85()
