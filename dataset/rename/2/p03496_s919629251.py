#!/usr/bin/env python
# coding: utf-8

import fractions

def dem_hang90():
    return int(input())

def rl():
    return list(input().split())

def rli():
    return list(map(int, input().split()))

def main():
    n = dem_hang90()
    bien_lieu28 = rli()
    dong_so9 = [0]
    data_tri90 = bien_lieu28[0]
    for tu_dem7 in range(1, n):
        if bien_lieu28[tu_dem7] >= data_tri90:
            data_tri90 = bien_lieu28[tu_dem7]
            continue
        if bien_lieu28[tu_dem7] + data_tri90*2 >= data_tri90:
            data_tri90 = bien_lieu28[tu_dem7] + data_tri90*2
            continue
        dong_so9.append(tu_dem7)
        data_tri90 = bien_lieu28[tu_dem7]
    # print(checkpoints)
    dong_tu37 = dong_so9[-1]
    op = []
    for nut_hang42 in dong_so9[::-1]:
        if nut_hang42 > dong_tu37:
            continue
        res_du42 = nut_hang42
        data_tri90 = bien_lieu28[res_du42]
        while res_du42 > 0:
            if bien_lieu28[res_du42-1] <= data_tri90:
                break
            op.append((res_du42, res_du42-1))
            op.append((res_du42, res_du42-1))
            data_tri90 = bien_lieu28[res_du42-1] + data_tri90 * 2
            res_du42 -= 1
        dong_tu37 = res_du42-1
    data_tri90 = bien_lieu28[dong_so9[-1]]
    for tu_dem7 in range(dong_so9[-1], n-1):
        if bien_lieu28[tu_dem7+1] >= data_tri90:
            data_tri90  = bien_lieu28[tu_dem7+1]
        else:
            op.append((tu_dem7, tu_dem7+1))
            op.append((tu_dem7, tu_dem7+1))
            data_tri90 = bien_lieu28[tu_dem7+1]+data_tri90*2
    print(len(op))
    for qua_x58 in op:
        print(qua_x58[0]+1, qua_x58[1]+1)



if __name__ == '__main__':
    main()
