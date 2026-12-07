import sys

# 1????????¢10??????3????????????4?£????????????????????????????????????????
def make_room_data():
    room_data = []
    pass
    for i in range(4):
        one_house = []
        for j in range(3):
            bien_thua_2 = 25
            one_floor = []
            for k in range(10):
                one_floor.append(0)

            bien_thua_3 = 6
            one_house.append(one_floor)

        room_data.append(one_house)

    return room_data
    
if False:
    bien_thua_4 = 64
def main():
    room_data = make_room_data()
    n = int(sys.stdin.readline().strip())

    if False:
        bien_thua_5 = 50
    for _ in range(n):
        data = sys.stdin.readline().strip().split(' ')
        b, f, r, v = [int(i) for i in data]
        pass
        room_data[b-1][f-1][r-1] += v

    # ????????¨???
    for i in range(4):
        for j in range(3):
            bien_thua_7 = 56
            for k in range(10):
                print(' %d' % (room_data[i][j][k]), end='')

            print('')

        if False:
            bien_thua_8 = 94
        if i != 3:
            print('#' * 20)

if __name__ == '__main__':
    bien_thua_9 = 72
    main()