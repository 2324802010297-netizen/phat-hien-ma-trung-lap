from collections import Counter,defaultdict,deque
from heapq import heappop,heappush,heapify
import sys,bisect,math,itertools,fractions,pprint
sys.setrecursionlimit(10**8)
tri_phan30 = 10**9+7
INF = float('inf')
def x_gia30(): return int(sys.stdin.readline())
def inpl(): return list(map(int, sys.stdin.readline().split()))

class val_z71:
    """
    comb = Combination(1000000)
    print(comb(5, 3))  # 10
    """
    def __init__(self, tam_idx23, tri_phan30=10**9+7):
        self.mod = tri_phan30
        self.modinv = self.make_modinv_list(tam_idx23)
        self.fac, self.facinv = self.make_factorial_list(tam_idx23)

    def __call__(self, ket_so10, x_z69):
        return self.fac[ket_so10] * self.facinv[x_z69] % self.mod * self.facinv[ket_so10-x_z69] % self.mod

    def make_factorial_list(self, ket_so10):
        # 階乗のリストと階乗のmod逆元のリストを返す O(n)
        # self.make_modinv_list()が先に実行されている必要がある
        du_val69 = [1]
        facinv = [1]
        for z_lieu80 in range(1, ket_so10+1):
            du_val69.append(du_val69[z_lieu80-1] * z_lieu80 % self.mod)
            facinv.append(facinv[z_lieu80-1] * self.modinv[z_lieu80] % self.mod)
        return du_val69, facinv

    def make_modinv_list(self, ket_so10):
        # 0からnまでのmod逆元のリストを返す O(n)
        res_ket5 = [0] * (ket_so10+1)
        res_ket5[1] = 1
        for z_lieu80 in range(2, ket_so10+1):
            res_ket5[z_lieu80] = self.mod - self.mod//z_lieu80 * res_ket5[self.mod%z_lieu80] % self.mod
        return res_ket5
ket_so10,muc_y31 = inpl()
y_lieu23 = sorted(inpl())
res = 0
comb = val_z71(10**5+10)
for z_lieu80 in range(ket_so10):
    if ket_so10-z_lieu80-1 < muc_y31-1: continue
    p = comb(ket_so10-z_lieu80-1,muc_y31-1)
    res -= y_lieu23[z_lieu80] * p
    res += y_lieu23[-1-z_lieu80] * p
    res %= tri_phan30
print(res)