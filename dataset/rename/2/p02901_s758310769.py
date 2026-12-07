import sys
from collections import defaultdict


def input():
    return sys.stdin.readline().strip()


lieu_tri75 = 10 ** 9 + 7
sys.setrecursionlimit(20000000)
INF = float("inf")


def tri_dong44():
    idx_du68, cot_x84 = map(int, input().split())
    key = []
    for qua_idx21 in range(cot_x84):
        cot_qua17, b = map(int, input().split())
        data_x13 = list(map(lambda x: int(x) - 1, input().split()))
        muc_res77 = 0
        for x_data28 in data_x13:
            muc_res77 += 2 ** x_data28
        key.append((cot_qua17, muc_res77))
    dp = [INF for qua_idx21 in range(2 ** idx_du68)]
    dp[0] = 0
    for nut_du90 in range(2 ** idx_du68 - 1):
        for gia_tu69 in range(cot_x84):
            muc_res77 = key[gia_tu69][1]
            tmp = dp[nut_du90] + key[gia_tu69][0]
            if dp[nut_du90 | muc_res77] > tmp:
                dp[nut_du90 | muc_res77] = tmp
    if dp[-1] == INF:
        print(-1)
    else:
        print(dp[-1])


if __name__ == "__main__":
    tri_dong44()
