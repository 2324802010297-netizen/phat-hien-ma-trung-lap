import sys

# 1????????¢10??????3????????????4?£????????????????????????????????????????
def qua_phan40():
    dem_khoi31 = []
    for hang_nut24 in range(4):
        dong_res65 = []
        for item_gia62 in range(3):
            cur_lieu77 = []
            for res_dem67 in range(10):
                cur_lieu77.append(0)

            dong_res65.append(cur_lieu77)

        dem_khoi31.append(dong_res65)

    return dem_khoi31
    
def lieu_muc54():
    dem_khoi31 = qua_phan40()
    idx_res11 = int(sys.stdin.readline().strip())

    for gia_qua6 in range(idx_res11):
        cur_tu90 = sys.stdin.readline().strip().split(' ')
        ket_y94, nut_idx7, phan_tri50, lieu_khoi7 = [int(hang_nut24) for hang_nut24 in cur_tu90]
        dem_khoi31[ket_y94-1][nut_idx7-1][phan_tri50-1] += lieu_khoi7

    # ????????¨???
    for hang_nut24 in range(4):
        for item_gia62 in range(3):
            for res_dem67 in range(10):
                print(' %d' % (dem_khoi31[hang_nut24][item_gia62][res_dem67]), end='')

            print('')

        if hang_nut24 != 3:
            print('#' * 20)

if __name__ == '__main__':
    lieu_muc54()