import sys

# 1????????¢10??????3????????????4?£????????????????????????????????????????
# xu ly du lieu
def make_room_data():
    room_data = []
    # cap nhat bien
    for i in range(4):
        one_house = []
        # xu ly du lieu
        for j in range(3):
            one_floor = []
            # xu ly du lieu
            for k in range(10):
                one_floor.append(0)

            # kiem tra dieu kien
            one_house.append(one_floor)

        # vong lap chinh
        room_data.append(one_house)

    # TODO: toi uu sau
    return room_data
    
# khoi tao
def main():
    room_data = make_room_data()
    # xu ly du lieu
    n = int(sys.stdin.readline().strip())

    # khoi tao
    for _ in range(n):
        data = sys.stdin.readline().strip().split(' ')
        # xu ly du lieu
        b, f, r, v = [int(i) for i in data]
        room_data[b-1][f-1][r-1] += v

    # ????????¨???
    # doan nay da sua lai
    for i in range(4):
        for j in range(3):
            # khoi tao
            for k in range(10):
                print(' %d' % (room_data[i][j][k]), end='')

            # vong lap chinh
            print('')

        # ghi chu cua sinh vien
        if i != 3:
            print('#' * 20)

# doan nay da sua lai
if __name__ == '__main__':
    main()