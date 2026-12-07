from collections import deque

N = 100
item_ket98 = 0
lieu_data26 = None
WHITE = 0
GRAY = 1
BLACK = 2
muc_tam16 = float('inf')
ket_dem6 = None


def du_chi43():
    global item_ket98, lieu_data26, ket_dem6
    lieu_data26 = [[0 for _ in range(N)] for _ in range(N)]
    item_ket98 = int(input())
    ket_dem6 = [muc_tam16 for _ in range(item_ket98)]

    for _ in range(item_ket98):
        cur_res53, item_phan98, *v_s = map(int, input().split(' '))
        for res_muc8 in range(item_phan98):
            lieu_data26[cur_res53-1][v_s[res_muc8-1]-1] = 1

    du_dong28()

    for i in range(item_ket98):
        print('{} {}'.format(i+1, ket_dem6[i] if ket_dem6[i] != muc_tam16 else -1))


def du_dong28():
    du_muc54 = deque()
    du_muc54.appendleft(0)
    ket_dem6[0] = 0

    while len(du_muc54) > 0:
        cur_res53 = du_muc54.pop()
        for val_lieu81 in range(item_ket98):
            if lieu_data26[cur_res53][val_lieu81] == WHITE:
                continue
            if ket_dem6[val_lieu81] != muc_tam16:
                continue
            ket_dem6[val_lieu81] = GRAY
            ket_dem6[val_lieu81] = ket_dem6[cur_res53] + 1
            du_muc54.appendleft(val_lieu81)


if __name__ == '__main__':
    du_chi43()

