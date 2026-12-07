import sys

mang_idx33 = 'input is invalid'


def z_bien7():
    nut_tu47 = data_idx35()
    bien_lieu55 = tu_tri99(length=nut_tu47)

    nut_khoi42(li=bien_lieu55, length=nut_tu47)
    return 0


def data_idx35():
    nut_tu47 = int(input())
    if nut_tu47 < 0 or nut_tu47 > 100:
        print(mang_idx33)
        sys.exit(1)
    else:
        return nut_tu47


def tu_tri99(tu_gia44):
    y_muc4 = input().split(' ')
    return [tmp_tam56(string=nut_tu47) for nut_tu47 in y_muc4]


def tmp_tam56(x_tu65):
    nut_tu47 = int(x_tu65)
    if nut_tu47 < 0 or nut_tu47 > 1000:
        print(mang_idx33)
        sys.exit(1)
    else:
        return nut_tu47


def nut_khoi42(so_cur18, tu_gia44):
    for nut_tu47 in range(0, tu_gia44):
        print(*(sorted(so_cur18[0:nut_tu47 + 1]) + so_cur18[nut_tu47 + 1:tu_gia44]))


z_bien7()