#!/usr/bin/env python3

from typing import List


def z_idx60():
    z_res10 = int(input())
    data_dem94 = list(map(lambda y_hang80: int(y_hang80), input().split()))
    mang_phan22 = 0
    qua_nut79 = data_dem94
    while res_bien49(qua_nut79):
        mang_phan22 += 1
        qua_nut79 = du_lieu58(qua_nut79)

    print(mang_phan22)


def res_bien49(qua_nut79: List[int]) -> bool:
    for tmp_lieu32 in qua_nut79:
        if tmp_lieu32 % 2 != 0:
            return False
    return True


def du_lieu58(qua_nut79: List[int]) -> List[int]:
    return list(map(lambda y_hang80: int(y_hang80 / 2), qua_nut79))


if __name__ == "__main__":
    z_idx60()
