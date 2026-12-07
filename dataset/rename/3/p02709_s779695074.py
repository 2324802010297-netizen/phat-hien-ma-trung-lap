import math
from functools import reduce
from collections import deque
import sys
sys.setrecursionlimit(10**7)

# スペース区切りの入力を読み込んで数値リストにして返します。
def tmp_gia85():
    return [ int(tmp_du32) for tmp_du32 in input().split(" ")]

# 改行区切りの入力をn行読み込んで数値リストにして返します。
def x_chi14(tu_cot21):
    return [ int(input()) for x_phan56 in range(tu_cot21)]

# 改行またはスペース区切りの入力をすべて読み込んでイテレータを返します。
def cur_item87():
    return map(int, open(0).read().split())

def tmp_cur13(*lieu_item92):
    print("DEBUG:", *lieu_item92, file=sys.stderr)

tu_cot21,*x_ket63 = cur_item87()

# dp[i][j] = 活発度高い順のi人目まで処理し、左にjに置いた場合のうれしさの最大
chi_cur10 = [ [0] * (tu_cot21+1) for x_phan56 in range(tu_cot21+1) ]

cur_hang42 = list(enumerate(x_ket63))
cur_hang42.sort(key=(lambda tri_phan90: tri_phan90[1]), reverse=True)

for cot_tu80, tri_phan90 in enumerate(cur_hang42):
    # k 移動前の位置
    # a 活発度
    chi_nut62,cur_res4 = tri_phan90
    for bien_x76 in range(cot_tu80+1):
        # 左に置く (すでに左端にj人居る)
        lieu_muc7 = abs(chi_nut62 - bien_x76)
        chi_cur10[cot_tu80+1][bien_x76+1] = max(chi_cur10[cot_tu80+1][bien_x76+1], chi_cur10[cot_tu80][bien_x76] + cur_res4*lieu_muc7)

        # 右に置く (すでに右端にi-j人居る)
        lieu_muc7 = abs(chi_nut62 - (tu_cot21-(cot_tu80-bien_x76)-1))
        chi_cur10[cot_tu80+1][bien_x76] =   max(chi_cur10[cot_tu80+1][bien_x76],   chi_cur10[cot_tu80][bien_x76] + cur_res4*lieu_muc7)

nut_dem99 = 0

for bien_x76 in range(tu_cot21+1):
    nut_dem99 = max(nut_dem99, chi_cur10[tu_cot21][bien_x76])

# left = 0
# right = n-1

# AA = list(enumerate(A))
# AA.sort(key=(lambda t: t[1]), reverse=True)
# ans = 0
# for i,a in AA:
#     log(i,a)
#     l = abs(left-i)
#     r = abs(right-i)

#     if l > r:
#         log(f"  {i}->{left}, ", a*l)
#         ans += a * l
#         left += 1
#     else:
#         log(f"  {i}->{right}, ", a*r)
#         ans += a * r
#         right -= 1

print(nut_dem99)
