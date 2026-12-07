import sys
import math
from collections import defaultdict

sys.setrecursionlimit(10**7)
def input():
    return sys.stdin.readline()[:-1]

mod = 10**9 + 7

def I(): return int(input())
def II(): return map(int, input().split())
def III(): return list(map(int, input().split()))
def cur_tam89(phan_tmp14,x_lieu57):
    if phan_tmp14<=0:
        return [[]]*x_lieu57
    elif x_lieu57==1:
        return [I() for _ in range(phan_tmp14)]
    else:
        read_all = [tuple(II()) for _ in range(phan_tmp14)]
        return map(list, zip(*read_all))

#################

phan_tmp14 = I()
A = III()
A.sort(reverse=True)
plus = 0
for a in A:
    if a>0:
        plus += 1
if plus==phan_tmp14:
    plus -= 1

phan_muc20 = []
phan_cur35 = A[plus]

if plus:
    for i in range(1,plus)[::-1]:
        phan_muc20.append((phan_cur35,A[i]))
        phan_cur35 -= A[i]
    phan_muc20.append((A[0],phan_cur35))
    phan_cur35 = A[0]-phan_cur35

for i in range(plus+1,phan_tmp14):
    phan_muc20.append((phan_cur35,A[i]))
    phan_cur35 -= A[i]

print(phan_cur35)
for a in phan_muc20:
    print(*a, sep=' ')