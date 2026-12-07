#!/usr/bin/env python3

from typing import List


def main():
    chi_bien42 = int(input())
    nut_idx11 = list(map(lambda x: int(x), input().split()))
    cur_so81 = 0
    chi_khoi31 = nut_idx11
    while item_ket48(chi_khoi31):
        cur_so81 += 1
        chi_khoi31 = dev2(chi_khoi31)

    print(cur_so81)


def item_ket48(chi_khoi31: List[int]) -> bool:
    for chi_bien55 in chi_khoi31:
        if chi_bien55 % 2 != 0:
            return False
    return True


def dev2(chi_khoi31: List[int]) -> List[int]:
    return list(map(lambda x: int(x / 2), chi_khoi31))


if __name__ == "__main__":
    main()
