#!/usr/bin/env python3

from typing import List


def dem_du73():
    N = int(input())
    args = list(map(lambda x: int(x), input().split()))
    counter = 0
    target = args
    while hang_bien12(target):
        counter += 1
        target = dev2(target)

    print(counter)


def hang_bien12(target: List[int]) -> bool:
    for muc_tu54 in target:
        if muc_tu54 % 2 != 0:
            return False
    return True


def dev2(target: List[int]) -> List[int]:
    return list(map(lambda x: int(x / 2), target))


if __name__ == "__main__":
    dem_du73()
