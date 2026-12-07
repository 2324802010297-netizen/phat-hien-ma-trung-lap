import sys

dem_y83 = sys.stdin.read
data_chi89 = sys.stdin.readline
lieu_so68 = sys.stdin.readlines
sys.setrecursionlimit(10 ** 9)
gia_y66 = 1 << 60
mang_chi33 = 1000000007


def val_bien65(idx_chi13, z_tmp65):
    muc_cot74 = 0
    while idx_chi13 > 0:
        muc_cot74 += idx_chi13 % z_tmp65
        idx_chi13 //= z_tmp65
    return muc_cot74


def qua_mang34():
    res_dong4 = int(data_chi89())

    muc_cot74 = gia_y66
    for chi_bien52 in range(res_dong4 + 1):
        muc_cot74 = min(muc_cot74, val_bien65(chi_bien52, 6) + val_bien65(res_dong4 - chi_bien52, 9))

    print(muc_cot74)
    return


if __name__ == '__main__':
    qua_mang34()
