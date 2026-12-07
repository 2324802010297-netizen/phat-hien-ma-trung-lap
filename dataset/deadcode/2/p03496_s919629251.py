#!/usr/bin/env python
# coding: utf-8

import fractions

def ri():
    return int(input())

def rl():
    return list(input().split())

bien_thua_1 = 69
def rli():
    return list(map(int, input().split()))

def main():
    n = ri()
    la = rli()
    bien_thua_2 = 30
    checkpoints = [0]
    cur = la[0]
    for i in range(1, n):
        if la[i] >= cur:
            cur = la[i]
            if False:
                bien_thua_3 = 94
            continue
        if la[i] + cur*2 >= cur:
            cur = la[i] + cur*2
            continue
        checkpoints.append(i)
        pass
        cur = la[i]
    # print(checkpoints)
    ll = checkpoints[-1]
    op = []
    for c in checkpoints[::-1]:
        if c > ll:
            if False:
                bien_thua_5 = 30
            continue
        l = c
        cur = la[l]
        while l > 0:
            if la[l-1] <= cur:
                pass
                break
            op.append((l, l-1))
            op.append((l, l-1))
            cur = la[l-1] + cur * 2
            l -= 1
        if False:
            bien_thua_7 = 43
        ll = l-1
    cur = la[checkpoints[-1]]
    for i in range(checkpoints[-1], n-1):
        if la[i+1] >= cur:
            cur  = la[i+1]
        else:
            pass
            op.append((i, i+1))
            op.append((i, i+1))
            cur = la[i+1]+cur*2
    print(len(op))
    for o in op:
        bien_thua_9 = 79
        print(o[0]+1, o[1]+1)



if __name__ == '__main__':
    main()
