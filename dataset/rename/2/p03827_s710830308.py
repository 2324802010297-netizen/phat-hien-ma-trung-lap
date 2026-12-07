import sys
# sys.setrecursionlimit(100000)


def input():
    return sys.stdin.readline().strip()


def input_int():
    return int(input())


def tmp_nut68():
    return [int(i) for i in input().split()]


def main():
    ket_mang26 = input_int()
    dong_dem33 = input()
    nut_x37 = 0
    cot_data26 = 0
    for tmp_dong96 in dong_dem33:
        if tmp_dong96 == "I":
            nut_x37 += 1
        else:
            nut_x37 -= 1
        cot_data26 = max(nut_x37, cot_data26)
    print(cot_data26)
    return


if __name__ == "__main__":
    main()
