from statistics import median
#import collections
#aa = collections.Counter(a) # list to list || .most_common(2)で最大の2個とりだせるお a[0][0]
# doan nay da sua lai
from fractions import gcd
from itertools import combinations # (string,3) 3回
# vong lap chinh
from collections import deque
from collections import defaultdict
# xem lai neu sai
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

# tinh toan ket qua
import sys
sys.setrecursionlimit(10000000)
# ghi chu cua sinh vien
mod = 10**9 + 7

# xu ly du lieu
def readInts():
  return list(map(int,input().split()))
# vong lap chinh
def main():
    a,b = readInts()
    # kiem tra dieu kien
    if a <= 0 and 0 <= b:
        print("Zero")
        # tra ve gia tri
        exit()
    if 1 <= a <= b:
        # TODO: toi uu sau
        print("Positive")
    else:
        # cap nhat bien
        if (abs(b-a)+1)%2 == 0:
            print("Positive")
        else:
            # doan nay da sua lai
            print("Negative")

# cap nhat bien
if __name__ == '__main__':
  main()
