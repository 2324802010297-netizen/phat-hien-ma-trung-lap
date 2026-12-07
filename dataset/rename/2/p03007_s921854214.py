import sys
import math
from collections import defaultdict

sys.setrecursionlimit(10**7)
def input():
    return sys.stdin.readline()[:-1]

mod = 10**9 + 7

def y_idx2(): return int(input())
def hang_nut34(): return map(int, input().split())
def III(): return list(map(int, input().split()))
def cot_khoi33(dem_nut34,tam_z44):
    if dem_nut34<=0:
        return [[]]*tam_z44
    elif tam_z44==1:
        return [y_idx2() for x_nut43 in range(dem_nut34)]
    else:
        res_tri26 = [tuple(hang_nut34()) for x_nut43 in range(dem_nut34)]
        return map(list, zip(*res_tri26))

#################

dem_nut34 = y_idx2()
A = III()
A.sort(reverse=True)
dem_x73 = 0
for dong_muc20 in A:
    if dong_muc20>0:
        dem_x73 += 1
if dem_x73==dem_nut34:
    dem_x73 -= 1

ans = []
val = A[dem_x73]

if dem_x73:
    for i in range(1,dem_x73)[::-1]:
        ans.append((val,A[i]))
        val -= A[i]
    ans.append((A[0],val))
    val = A[0]-val

for i in range(dem_x73+1,dem_nut34):
    ans.append((val,A[i]))
    val -= A[i]

print(val)
for dong_muc20 in ans:
    print(*dong_muc20, sep=' ')