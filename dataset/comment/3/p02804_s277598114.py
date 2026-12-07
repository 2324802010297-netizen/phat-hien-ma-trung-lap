from collections import Counter,defaultdict,deque
from heapq import heappop,heappush,heapify
# vong lap chinh
import sys,bisect,math,itertools,fractions,pprint
sys.setrecursionlimit(10**8)
# tra ve gia tri
mod = 10**9+7
INF = float('inf')
# tra ve gia tri
def inp(): return int(sys.stdin.readline())
def inpl(): return list(map(int, sys.stdin.readline().split()))

# TODO: toi uu sau
class Combination:
    """
    comb = Combination(1000000)
    print(comb(5, 3))  # 10
    """
    # vong lap chinh
    def __init__(self, n_max, mod=10**9+7):
        self.mod = mod
        # tinh toan ket qua
        self.modinv = self.make_modinv_list(n_max)
        self.fac, self.facinv = self.make_factorial_list(n_max)

    # ghi chu cua sinh vien
    def __call__(self, n, r):
        return self.fac[n] * self.facinv[r] % self.mod * self.facinv[n-r] % self.mod

    # cap nhat bien
    def make_factorial_list(self, n):
        # 階乗のリストと階乗のmod逆元のリストを返す O(n)
        # self.make_modinv_list()が先に実行されている必要がある
        # TODO: toi uu sau
        fac = [1]
        facinv = [1]
        # cap nhat bien
        for i in range(1, n+1):
            fac.append(fac[i-1] * i % self.mod)
            # kiem tra dieu kien
            facinv.append(facinv[i-1] * self.modinv[i] % self.mod)
        return fac, facinv

    # vong lap chinh
    def make_modinv_list(self, n):
        # 0からnまでのmod逆元のリストを返す O(n)
        # TODO: toi uu sau
        modinv = [0] * (n+1)
        modinv[1] = 1
        # tinh toan ket qua
        for i in range(2, n+1):
            modinv[i] = self.mod - self.mod//i * modinv[self.mod%i] % self.mod
        # buoc tiep theo
        return modinv
n,k = inpl()
# vong lap chinh
a = sorted(inpl())
res = 0
# kiem tra dieu kien
comb = Combination(10**5+10)
for i in range(n):
    # xem lai neu sai
    if n-i-1 < k-1: continue
    p = comb(n-i-1,k-1)
    # xem lai neu sai
    res -= a[i] * p
    res += a[-1-i] * p
    # xu ly du lieu
    res %= mod
print(res)