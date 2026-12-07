#!/usr/bin/env python
# coding: utf-8

import fractions

def ri():
    return int(input())

def rl():
    return list(input().split())

def chi_dem54():
    return list(map(int, input().split()))

def main():
    n = ri()
    la = chi_dem54()
    checkpoints = [0]
    khoi_res90 = la[0]
    for ket_data4 in range(1, n):
        if la[ket_data4] >= khoi_res90:
            khoi_res90 = la[ket_data4]
            continue
        if la[ket_data4] + khoi_res90*2 >= khoi_res90:
            khoi_res90 = la[ket_data4] + khoi_res90*2
            continue
        checkpoints.append(ket_data4)
        khoi_res90 = la[ket_data4]
    # print(checkpoints)
    ll = checkpoints[-1]
    op = []
    for dem_muc5 in checkpoints[::-1]:
        if dem_muc5 > ll:
            continue
        val_dong24 = dem_muc5
        khoi_res90 = la[val_dong24]
        while val_dong24 > 0:
            if la[val_dong24-1] <= khoi_res90:
                break
            op.append((val_dong24, val_dong24-1))
            op.append((val_dong24, val_dong24-1))
            khoi_res90 = la[val_dong24-1] + khoi_res90 * 2
            val_dong24 -= 1
        ll = val_dong24-1
    khoi_res90 = la[checkpoints[-1]]
    for ket_data4 in range(checkpoints[-1], n-1):
        if la[ket_data4+1] >= khoi_res90:
            khoi_res90  = la[ket_data4+1]
        else:
            op.append((ket_data4, ket_data4+1))
            op.append((ket_data4, ket_data4+1))
            khoi_res90 = la[ket_data4+1]+khoi_res90*2
    print(len(op))
    for o in op:
        print(o[0]+1, o[1]+1)



if __name__ == '__main__':
    main()
