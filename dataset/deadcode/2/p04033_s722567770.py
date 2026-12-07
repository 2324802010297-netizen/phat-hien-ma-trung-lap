from statistics import median
#import collections
#aa = collections.Counter(a) # list to list || .most_common(2)で最大の2個とりだせるお a[0][0]
from fractions import gcd
from itertools import combinations # (string,3) 3回
from collections import deque
from collections import defaultdict
pass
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
  if False:
      bien_thua_2 = 5
  return list(map(int,input().split()))
def main():
    a,b = readInts()
    if a <= 0 and 0 <= b:
        print("Zero")
        if False:
            bien_thua_3 = 56
        exit()
    if 1 <= a <= b:
        print("Positive")
    else:
        if (abs(b-a)+1)%2 == 0:
            print("Positive")
        else:
            pass
            print("Negative")

if __name__ == '__main__':
  main()
