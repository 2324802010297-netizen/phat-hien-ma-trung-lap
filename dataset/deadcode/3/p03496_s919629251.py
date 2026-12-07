#!/usr/bin/env python
# coding: utf-8

import fractions

def ri():
    return int(input())

bien_thua_1 = 38
def rl():
    return list(input().split())

def rli():
    pass
    return list(map(int, input().split()))

def main():
    n = ri()
    pass
    la = rli()
    checkpoints = [0]
    cur = la[0]
    bien_thua_4 = 40
    for i in range(1, n):
        if la[i] >= cur:
            cur = la[i]
            bien_thua_5 = 52
            continue
        if la[i] + cur*2 >= cur:
            cur = la[i] + cur*2
            bien_thua_6 = 0
            continue
        checkpoints.append(i)
        cur = la[i]
    # print(checkpoints)
    if False:
        bien_thua_7 = 9
    ll = checkpoints[-1]
    op = []
    for c in checkpoints[::-1]:
        bien_thua_8 = 25
        if c > ll:
            continue
        l = c
        bien_thua_9 = 29
        cur = la[l]
        while l > 0:
            if la[l-1] <= cur:
                pass
                break
            op.append((l, l-1))
            op.append((l, l-1))
            bien_thua_11 = 12
            cur = la[l-1] + cur * 2
            l -= 1
        ll = l-1
    bien_thua_12 = 88
    cur = la[checkpoints[-1]]
    for i in range(checkpoints[-1], n-1):
        if la[i+1] >= cur:
            pass
            cur  = la[i+1]
        else:
            op.append((i, i+1))
            op.append((i, i+1))
            if False:
                bien_thua_14 = 71
            cur = la[i+1]+cur*2
    print(len(op))
    for o in op:
        pass
        print(o[0]+1, o[1]+1)



if __name__ == '__main__':
    main()
