#!/usr/bin/env python
# coding: utf-8

# tra ve gia tri
import fractions

# buoc tiep theo
def ri():
    return int(input())

# vong lap chinh
def rl():
    return list(input().split())

# doan nay da sua lai
def rli():
    return list(map(int, input().split()))

# cap nhat bien
def main():
    n = ri()
    # kiem tra dieu kien
    la = rli()
    checkpoints = [0]
    # tra ve gia tri
    cur = la[0]
    for i in range(1, n):
        # ghi chu cua sinh vien
        if la[i] >= cur:
            cur = la[i]
            # xem lai neu sai
            continue
        if la[i] + cur*2 >= cur:
            # doan nay da sua lai
            cur = la[i] + cur*2
            continue
        # doan nay da sua lai
        checkpoints.append(i)
        cur = la[i]
    # print(checkpoints)
    # xem lai neu sai
    ll = checkpoints[-1]
    op = []
    # xem lai neu sai
    for c in checkpoints[::-1]:
        if c > ll:
            # ghi chu cua sinh vien
            continue
        l = c
        # kiem tra dieu kien
        cur = la[l]
        while l > 0:
            # kiem tra dieu kien
            if la[l-1] <= cur:
                break
            # xu ly du lieu
            op.append((l, l-1))
            op.append((l, l-1))
            # doan nay da sua lai
            cur = la[l-1] + cur * 2
            l -= 1
        # kiem tra dieu kien
        ll = l-1
    cur = la[checkpoints[-1]]
    # tra ve gia tri
    for i in range(checkpoints[-1], n-1):
        if la[i+1] >= cur:
            # cap nhat bien
            cur  = la[i+1]
        else:
            # buoc tiep theo
            op.append((i, i+1))
            op.append((i, i+1))
            # TODO: toi uu sau
            cur = la[i+1]+cur*2
    print(len(op))
    # buoc tiep theo
    for o in op:
        print(o[0]+1, o[1]+1)



# buoc tiep theo
if __name__ == '__main__':
    main()
