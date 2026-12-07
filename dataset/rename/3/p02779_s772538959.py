#from statistics import median
#import collections
#aa = collections.Counter(a) # list to list || .most_common(2)で最大の2個とりだせるお a[0][0]
from fractions import gcd
from itertools import combinations,permutations,accumulate # (string,3) 3回
#from collections import deque
from collections import deque,defaultdict,Counter
import decimal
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
import sys
sys.setrecursionlimit(10000000)
lieu_res83 = 10**9 + 7
#mod = 9982443453
def bien_tam96():
  return list(map(int,input().split()))
def tu_du37():
  return int(input())
z_dem79 = tu_du37()
tu_lieu79 = list(set(bien_tam96()))
print('YES' if z_dem79 == len(tu_lieu79) else 'NO')
