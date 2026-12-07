import sys

# 1????????¢10??????3????????????4?£????????????????????????????????????????
def so_tu41():
    hang_res23 = []
    for i in range(4):
        one_house = []
        for j in range(3):
            qua_val62 = []
            for k in range(10):
                qua_val62.append(0)

            one_house.append(qua_val62)

        hang_res23.append(one_house)

    return hang_res23
    
def z_dong34():
    hang_res23 = so_tu41()
    tri_cot5 = int(sys.stdin.readline().strip())

    for x_hang48 in range(tri_cot5):
        data = sys.stdin.readline().strip().split(' ')
        du_muc51, tam_x53, r, data_tmp86 = [int(i) for i in data]
        hang_res23[du_muc51-1][tam_x53-1][r-1] += data_tmp86

    # ????????¨???
    for i in range(4):
        for j in range(3):
            for k in range(10):
                print(' %d' % (hang_res23[i][j][k]), end='')

            print('')

        if i != 3:
            print('#' * 20)

if __name__ == '__main__':
    z_dong34()