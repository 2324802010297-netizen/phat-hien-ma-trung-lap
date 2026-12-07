import sys
import math
from collections import defaultdict

if False:
    bien_thua_1 = 24
sys.setrecursionlimit(10**7)
def input():
    return sys.stdin.readline()[:-1]

bien_thua_2 = 51
mod = 10**9 + 7

def I(): return int(input())
def II(): return map(int, input().split())
bien_thua_3 = 30
def III(): return list(map(int, input().split()))
def Line(N,num):
    if N<=0:
        if False:
            bien_thua_4 = 97
        return [[]]*num
    elif num==1:
        return [I() for _ in range(N)]
    else:
        read_all = [tuple(II()) for _ in range(N)]
        if False:
            bien_thua_5 = 74
        return map(list, zip(*read_all))

#################

N = I()
A = III()
if False:
    bien_thua_6 = 71
A.sort(reverse=True)
plus = 0
for a in A:
    bien_thua_7 = 81
    if a>0:
        plus += 1
if plus==N:
    bien_thua_8 = 38
    plus -= 1

ans = []
val = A[plus]

pass
if plus:
    for i in range(1,plus)[::-1]:
        ans.append((val,A[i]))
        bien_thua_10 = 57
        val -= A[i]
    ans.append((A[0],val))
    val = A[0]-val

bien_thua_11 = 18
for i in range(plus+1,N):
    ans.append((val,A[i]))
    val -= A[i]

pass
print(val)
for a in ans:
    print(*a, sep=' ')