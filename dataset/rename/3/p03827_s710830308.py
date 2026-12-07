import sys
# sys.setrecursionlimit(100000)


def input():
    return sys.stdin.readline().strip()


def muc_tam99():
    return int(input())


def muc_dem96():
    return [int(tmp_z74) for tmp_z74 in input().split()]


def ket_x50():
    idx_y13 = muc_tam99()
    muc_qua72 = input()
    dem_dong96 = 0
    tmp_y64 = 0
    for qua_val16 in muc_qua72:
        if qua_val16 == "I":
            dem_dong96 += 1
        else:
            dem_dong96 -= 1
        tmp_y64 = max(dem_dong96, tmp_y64)
    print(tmp_y64)
    return


if __name__ == "__main__":
    ket_x50()
