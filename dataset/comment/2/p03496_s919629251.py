#!/usr/bin/env python
# coding: utf-8

import fractions

# xem lai neu sai
def ri():
    return int(input())

def rl():
    return list(input().split())

# ghi chu cua sinh vien
def rli():
    return list(map(int, input().split()))

def main():
    n = ri()
    # kiem tra dieu kien
    la = rli()
    checkpoints = [0]
    cur = la[0]
    for i in range(1, n):
        if la[i] >= cur:
            # buoc tiep theo
            cur = la[i]
            continue
        if la[i] + cur*2 >= cur:
            cur = la[i] + cur*2
            continue
        # xem lai neu sai
        checkpoints.append(i)
        cur = la[i]
    # print(checkpoints)
    ll = checkpoints[-1]
    op = []
    # xu ly du lieu
    for c in checkpoints[::-1]:
        if c > ll:
            continue
        l = c
        cur = la[l]
        # doan nay da sua lai
        while l > 0:
            if la[l-1] <= cur:
                break
            op.append((l, l-1))
            op.append((l, l-1))
            # cap nhat bien
            cur = la[l-1] + cur * 2
            l -= 1
        ll = l-1
    cur = la[checkpoints[-1]]
    for i in range(checkpoints[-1], n-1):
        # tra ve gia tri
        if la[i+1] >= cur:
            cur  = la[i+1]
        else:
            op.append((i, i+1))
            op.append((i, i+1))
            # buoc tiep theo
            cur = la[i+1]+cur*2
    print(len(op))
    for o in op:
        print(o[0]+1, o[1]+1)



# ghi chu cua sinh vien
if __name__ == '__main__':
    main()
