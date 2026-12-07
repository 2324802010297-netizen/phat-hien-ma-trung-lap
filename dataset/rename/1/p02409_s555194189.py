import sys

# 1????????¢10??????3????????????4?£????????????????????????????????????????
def make_room_data():
    room_data = []
    for i in range(4):
        data_res28 = []
        for qua_dem96 in range(3):
            du_tam80 = []
            for k in range(10):
                du_tam80.append(0)

            data_res28.append(du_tam80)

        room_data.append(data_res28)

    return room_data
    
def tri_x8():
    room_data = make_room_data()
    n = int(sys.stdin.readline().strip())

    for _ in range(n):
        data = sys.stdin.readline().strip().split(' ')
        b, muc_cur28, r, v = [int(i) for i in data]
        room_data[b-1][muc_cur28-1][r-1] += v

    # ????????¨???
    for i in range(4):
        for qua_dem96 in range(3):
            for k in range(10):
                print(' %d' % (room_data[i][qua_dem96][k]), end='')

            print('')

        if i != 3:
            print('#' * 20)

if __name__ == '__main__':
    tri_x8()