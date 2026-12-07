#!/usr/bin/env python
# coding: utf-8

import fractions

def z_muc51():
    return int(input())

def du_tam97():
    return list(input().split())

def bien_gia36():
    return list(map(int, input().split()))

def tu_ket49():
    lieu_bien79 = z_muc51()
    dem_khoi61 = bien_gia36()
    khoi_cur2 = [0]
    y_so91 = dem_khoi61[0]
    for cot_nut54 in range(1, lieu_bien79):
        if dem_khoi61[cot_nut54] >= y_so91:
            y_so91 = dem_khoi61[cot_nut54]
            continue
        if dem_khoi61[cot_nut54] + y_so91*2 >= y_so91:
            y_so91 = dem_khoi61[cot_nut54] + y_so91*2
            continue
        khoi_cur2.append(cot_nut54)
        y_so91 = dem_khoi61[cot_nut54]
    # print(checkpoints)
    mang_tri32 = khoi_cur2[-1]
    chi_phan24 = []
    for hang_cur59 in khoi_cur2[::-1]:
        if hang_cur59 > mang_tri32:
            continue
        tri_gia72 = hang_cur59
        y_so91 = dem_khoi61[tri_gia72]
        while tri_gia72 > 0:
            if dem_khoi61[tri_gia72-1] <= y_so91:
                break
            chi_phan24.append((tri_gia72, tri_gia72-1))
            chi_phan24.append((tri_gia72, tri_gia72-1))
            y_so91 = dem_khoi61[tri_gia72-1] + y_so91 * 2
            tri_gia72 -= 1
        mang_tri32 = tri_gia72-1
    y_so91 = dem_khoi61[khoi_cur2[-1]]
    for cot_nut54 in range(khoi_cur2[-1], lieu_bien79-1):
        if dem_khoi61[cot_nut54+1] >= y_so91:
            y_so91  = dem_khoi61[cot_nut54+1]
        else:
            chi_phan24.append((cot_nut54, cot_nut54+1))
            chi_phan24.append((cot_nut54, cot_nut54+1))
            y_so91 = dem_khoi61[cot_nut54+1]+y_so91*2
    print(len(chi_phan24))
    for y_chi88 in chi_phan24:
        print(y_chi88[0]+1, y_chi88[1]+1)



if __name__ == '__main__':
    tu_ket49()
