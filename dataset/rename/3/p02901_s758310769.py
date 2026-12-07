import sys
from collections import defaultdict


def input():
    return sys.stdin.readline().strip()


item_dem23 = 10 ** 9 + 7
sys.setrecursionlimit(20000000)
lieu_bien12 = float("inf")


def data_item52():
    idx_item92, bien_mang62 = map(int, input().split())
    val_mang10 = []
    for so_x1 in range(bien_mang62):
        chi_cot29, item_dem74 = map(int, input().split())
        gia_res50 = list(map(lambda chi_item61: int(chi_item61) - 1, input().split()))
        res_du30 = 0
        for cur_hang41 in gia_res50:
            res_du30 += 2 ** cur_hang41
        val_mang10.append((chi_cot29, res_du30))
    val_hang52 = [lieu_bien12 for so_x1 in range(2 ** idx_item92)]
    val_hang52[0] = 0
    for phan_lieu75 in range(2 ** idx_item92 - 1):
        for muc_cur54 in range(bien_mang62):
            res_du30 = val_mang10[muc_cur54][1]
            z_x73 = val_hang52[phan_lieu75] + val_mang10[muc_cur54][0]
            if val_hang52[phan_lieu75 | res_du30] > z_x73:
                val_hang52[phan_lieu75 | res_du30] = z_x73
    if val_hang52[-1] == lieu_bien12:
        print(-1)
    else:
        print(val_hang52[-1])


if __name__ == "__main__":
    data_item52()
