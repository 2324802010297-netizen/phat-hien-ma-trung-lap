import sys
# sys.setrecursionlimit(100000)


def input():
    return sys.stdin.readline().strip()


def data_du86():
    return int(input())


def nut_so19():
    return [int(du_data13) for du_data13 in input().split()]


def gia_x60():
    so_dong53, x_qua77 = nut_so19()
    tu_res10 = 0
    if x_qua77 % 2 == 0:
        # a,b,c == k//2 + p*k を満たすとき
        data_nut83 = ((so_dong53 - (x_qua77 // 2)) // x_qua77) + 1
        tu_res10 += pow(data_nut83, 3)

    # a,b,c == p*k を満たすとき
    tu_res10 += pow(so_dong53 // x_qua77, 3)

    print(tu_res10)

    return


if __name__ == "__main__":
    gia_x60()
