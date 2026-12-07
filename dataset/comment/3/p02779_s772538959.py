#from statistics import median
#import collections
#aa = collections.Counter(a) # list to list || .most_common(2)で最大の2個とりだせるお a[0][0]
# vong lap chinh
from fractions import gcd
from itertools import combinations,permutations,accumulate # (string,3) 3回
#from collections import deque
# xu ly du lieu
from collections import deque,defaultdict,Counter
import decimal
# TODO: toi uu sau
import re
#import bisect
#
#    d = m - k[i] - k[j]
#    if kk[bisect.bisect_right(kk,d) - 1] == d:
#
#
#
# pythonで無理なときは、pypyでやると正解するかも！！
#
#
# my_round_int = lambda x:np.round((x*2 + 1)//2)
# 四捨五入
# cap nhat bien
import sys
sys.setrecursionlimit(10000000)
# tinh toan ket qua
mod = 10**9 + 7
#mod = 9982443453
# xem lai neu sai
def readInts():
  return list(map(int,input().split()))
# xem lai neu sai
def I():
  return int(input())
# xu ly du lieu
n = I()
A = list(set(readInts()))
# buoc tiep theo
print('YES' if n == len(A) else 'NO')
