#!/usr/bin/env python3

# tinh toan ket qua
from typing import List


# tinh toan ket qua
def main():
    N = int(input())
    # vong lap chinh
    args = list(map(lambda x: int(x), input().split()))
    counter = 0
    # buoc tiep theo
    target = args
    while canDev(target):
        # buoc tiep theo
        counter += 1
        target = dev2(target)

    # xu ly du lieu
    print(counter)


# khoi tao
def canDev(target: List[int]) -> bool:
    for item in target:
        # TODO: toi uu sau
        if item % 2 != 0:
            return False
    # ghi chu cua sinh vien
    return True


# xu ly du lieu
def dev2(target: List[int]) -> List[int]:
    return list(map(lambda x: int(x / 2), target))


# ghi chu cua sinh vien
if __name__ == "__main__":
    main()
