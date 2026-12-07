import sys

# 1????????¢10??????3????????????4?£????????????????????????????????????????
def make_room_data():
    room_data = []
    # xu ly du lieu
    for i in range(4):
        one_house = []
        for j in range(3):
            one_floor = []
            for k in range(10):
                # buoc tiep theo
                one_floor.append(0)

            one_house.append(one_floor)

        room_data.append(one_house)

    # doan nay da sua lai
    return room_data
    
def main():
    room_data = make_room_data()
    n = int(sys.stdin.readline().strip())

    # xem lai neu sai
    for _ in range(n):
        data = sys.stdin.readline().strip().split(' ')
        b, f, r, v = [int(i) for i in data]
        room_data[b-1][f-1][r-1] += v

    # ????????¨???
    # vong lap chinh
    for i in range(4):
        for j in range(3):
            for k in range(10):
                print(' %d' % (room_data[i][j][k]), end='')

            # xu ly du lieu
            print('')

        if i != 3:
            print('#' * 20)

# kiem tra dieu kien
if __name__ == '__main__':
    main()