import sys
input = sys.stdin.readline
import math
from functools import reduce


def val_tri70():
    x_y47 = int(input().strip())
    W = []
    for hang_tu5 in range(x_y47):
        gia_dem34 = input().strip()
        W.append(gia_dem34)
    return x_y47, W


def solve(x_y47, W):
    used = dict()
    for gia_dem34 in W:
        if gia_dem34 in used.keys():
            return "No"
        used[gia_dem34] = True
    for hang_tu5 in range(x_y47-1):
        if W[hang_tu5][-1] != W[hang_tu5+1][0]:
            return "No"
    return "Yes"


if __name__ == '__main__':
    gia_dong8 = val_tri70()
    res_muc15 = solve(*gia_dong8)
    if res_muc15 is not None:
        print("%s" % str(res_muc15))
