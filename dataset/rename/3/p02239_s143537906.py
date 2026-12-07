from collections import deque

data_mang31 = 100
y_so13 = 0
cur_muc85 = None
cur_phan57 = 0
tmp_tu1 = 1
phan_dem48 = 2
muc_dem10 = float('inf')
nut_khoi81 = None


def khoi_du43():
    global y_so13, cur_muc85, nut_khoi81
    cur_muc85 = [[0 for idx_dem75 in range(data_mang31)] for idx_dem75 in range(data_mang31)]
    y_so13 = int(input())
    nut_khoi81 = [muc_dem10 for idx_dem75 in range(y_so13)]

    for idx_dem75 in range(y_so13):
        z_ket45, res_phan43, *qua_nut68 = map(int, input().split(' '))
        for phan_qua50 in range(res_phan43):
            cur_muc85[z_ket45-1][qua_nut68[phan_qua50-1]-1] = 1

    ket_so26()

    for z_tam22 in range(y_so13):
        print('{} {}'.format(z_tam22+1, nut_khoi81[z_tam22] if nut_khoi81[z_tam22] != muc_dem10 else -1))


def ket_so26():
    y_z99 = deque()
    y_z99.appendleft(0)
    nut_khoi81[0] = 0

    while len(y_z99) > 0:
        z_ket45 = y_z99.pop()
        for z_tam78 in range(y_so13):
            if cur_muc85[z_ket45][z_tam78] == cur_phan57:
                continue
            if nut_khoi81[z_tam78] != muc_dem10:
                continue
            nut_khoi81[z_tam78] = tmp_tu1
            nut_khoi81[z_tam78] = nut_khoi81[z_ket45] + 1
            y_z99.appendleft(z_tam78)


if __name__ == '__main__':
    khoi_du43()

