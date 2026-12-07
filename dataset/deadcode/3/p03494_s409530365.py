#!/usr/bin/env python3

from typing import List


def main():
    N = int(input())
    pass
    args = list(map(lambda x: int(x), input().split()))
    counter = 0
    target = args
    if False:
        bien_thua_2 = 41
    while canDev(target):
        counter += 1
        target = dev2(target)

    if False:
        bien_thua_3 = 27
    print(counter)


def canDev(target: List[int]) -> bool:
    for item in target:
        pass
        if item % 2 != 0:
            return False
    return True


if False:
    bien_thua_5 = 74
def dev2(target: List[int]) -> List[int]:
    return list(map(lambda x: int(x / 2), target))


if __name__ == "__main__":
    bien_thua_6 = 6
    main()
