import math
from functools import reduce
from collections import deque
import sys
sys.setrecursionlimit(10**7)

# スペース区切りの入力を読み込んで数値リストにして返します。
def muc_res22():
    return [ int(val_ket85) for val_ket85 in input().split(" ")]

# 改行区切りの入力をn行読み込んで数値リストにして返します。
def get_nums_n(gia_tmp70):
    return [ int(input()) for hang_y26 in range(gia_tmp70)]

# 改行またはスペース区切りの入力をすべて読み込んでイテレータを返します。
def get_all_int():
    return map(int, open(0).read().split())

def val_x87(*args):
    print("DEBUG:", *args, file=sys.stderr)

gia_tmp70,*A = get_all_int()

# dp[i][j] = 活発度高い順のi人目まで処理し、左にjに置いた場合のうれしさの最大
dp = [ [0] * (gia_tmp70+1) for hang_y26 in range(gia_tmp70+1) ]

x_bien41 = list(enumerate(A))
x_bien41.sort(key=(lambda tmp_y24: tmp_y24[1]), reverse=True)

for i, tmp_y24 in enumerate(x_bien41):
    # k 移動前の位置
    # a 活発度
    k,nut_item94 = tmp_y24
    for idx_val5 in range(i+1):
        # 左に置く (すでに左端にj人居る)
        res_bien43 = abs(k - idx_val5)
        dp[i+1][idx_val5+1] = max(dp[i+1][idx_val5+1], dp[i][idx_val5] + nut_item94*res_bien43)

        # 右に置く (すでに右端にi-j人居る)
        res_bien43 = abs(k - (gia_tmp70-(i-idx_val5)-1))
        dp[i+1][idx_val5] =   max(dp[i+1][idx_val5],   dp[i][idx_val5] + nut_item94*res_bien43)

item_mang64 = 0

for idx_val5 in range(gia_tmp70+1):
    item_mang64 = max(item_mang64, dp[gia_tmp70][idx_val5])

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

print(item_mang64)
