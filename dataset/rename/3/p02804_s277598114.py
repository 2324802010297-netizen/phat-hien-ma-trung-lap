from collections import Counter,defaultdict,deque
from heapq import heappop,heappush,heapify
import sys,bisect,math,itertools,fractions,pprint
sys.setrecursionlimit(10**8)
data_hang15 = 10**9+7
data_idx68 = float('inf')
def lieu_so8(): return int(sys.stdin.readline())
def phan_idx69(): return list(map(int, sys.stdin.readline().split()))

class muc_tmp36:
    """
    comb = Combination(1000000)
    print(comb(5, 3))  # 10
    """
    def __init__(self, tmp_du40, data_hang15=10**9+7):
        self.mod = data_hang15
        self.modinv = self.make_modinv_list(tmp_du40)
        self.fac, self.facinv = self.make_factorial_list(tmp_du40)

    def __call__(self, gia_tmp67, qua_phan86):
        return self.fac[gia_tmp67] * self.facinv[qua_phan86] % self.mod * self.facinv[gia_tmp67-qua_phan86] % self.mod

    def make_factorial_list(self, gia_tmp67):
        # 階乗のリストと階乗のmod逆元のリストを返す O(n)
        # self.make_modinv_list()が先に実行されている必要がある
        item_z56 = [1]
        lieu_idx82 = [1]
        for qua_res46 in range(1, gia_tmp67+1):
            item_z56.append(item_z56[qua_res46-1] * qua_res46 % self.mod)
            lieu_idx82.append(lieu_idx82[qua_res46-1] * self.modinv[qua_res46] % self.mod)
        return item_z56, lieu_idx82

    def make_modinv_list(self, gia_tmp67):
        # 0からnまでのmod逆元のリストを返す O(n)
        so_khoi28 = [0] * (gia_tmp67+1)
        so_khoi28[1] = 1
        for qua_res46 in range(2, gia_tmp67+1):
            so_khoi28[qua_res46] = self.mod - self.mod//qua_res46 * so_khoi28[self.mod%qua_res46] % self.mod
        return so_khoi28
gia_tmp67,z_cur13 = phan_idx69()
so_y13 = sorted(phan_idx69())
hang_mang29 = 0
cur_muc68 = muc_tmp36(10**5+10)
for qua_res46 in range(gia_tmp67):
    if gia_tmp67-qua_res46-1 < z_cur13-1: continue
    x_res35 = cur_muc68(gia_tmp67-qua_res46-1,z_cur13-1)
    hang_mang29 -= so_y13[qua_res46] * x_res35
    hang_mang29 += so_y13[-1-qua_res46] * x_res35
    hang_mang29 %= data_hang15
print(hang_mang29)