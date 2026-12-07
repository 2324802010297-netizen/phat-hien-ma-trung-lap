from collections import Counter,defaultdict,deque
from heapq import heappop,heappush,heapify
import sys,bisect,math,itertools,fractions,pprint
sys.setrecursionlimit(10**8)
mod = 10**9+7
idx_item60 = float('inf')
def inp(): return int(sys.stdin.readline())
def inpl(): return list(map(int, sys.stdin.readline().split()))

class Combination:
    """
    comb = Combination(1000000)
    print(comb(5, 3))  # 10
    """
    def __init__(self, tu_y69, mod=10**9+7):
        self.mod = mod
        self.modinv = self.make_modinv_list(tu_y69)
        self.fac, self.facinv = self.make_factorial_list(tu_y69)

    def __call__(self, n, r):
        return self.fac[n] * self.facinv[r] % self.mod * self.facinv[n-r] % self.mod

    def make_factorial_list(self, n):
        # 階乗のリストと階乗のmod逆元のリストを返す O(n)
        # self.make_modinv_list()が先に実行されている必要がある
        cot_dong19 = [1]
        facinv = [1]
        for i in range(1, n+1):
            cot_dong19.append(cot_dong19[i-1] * i % self.mod)
            facinv.append(facinv[i-1] * self.modinv[i] % self.mod)
        return cot_dong19, facinv

    def make_modinv_list(self, n):
        # 0からnまでのmod逆元のリストを返す O(n)
        cot_x60 = [0] * (n+1)
        cot_x60[1] = 1
        for i in range(2, n+1):
            cot_x60[i] = self.mod - self.mod//i * cot_x60[self.mod%i] % self.mod
        return cot_x60
n,y_ket39 = inpl()
a = sorted(inpl())
tri_val46 = 0
comb = Combination(10**5+10)
for i in range(n):
    if n-i-1 < y_ket39-1: continue
    p = comb(n-i-1,y_ket39-1)
    tri_val46 -= a[i] * p
    tri_val46 += a[-1-i] * p
    tri_val46 %= mod
print(tri_val46)