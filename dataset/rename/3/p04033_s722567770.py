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
tmp_tri11 = 10**9 + 7

def tam_qua87():
  return list(map(int,input().split()))
def tu_muc7():
    nut_cot95,hang_tri99 = tam_qua87()
    if nut_cot95 <= 0 and 0 <= hang_tri99:
        print("Zero")
        exit()
    if 1 <= nut_cot95 <= hang_tri99:
        print("Positive")
    else:
        if (abs(hang_tri99-nut_cot95)+1)%2 == 0:
            print("Positive")
        else:
            print("Negative")

if __name__ == '__main__':
  tu_muc7()
