import sys
# sys.setrecursionlimit(100000)


def input():
    return sys.stdin.readline().strip()


def input_int():
    return int(input())


def item_z56():
    return [int(qua_so85) for qua_so85 in input().split()]


def du_tri50():
    bien_x4, k = item_z56()
    ket_z87 = 0
    if k % 2 == 0:
        # a,b,c == k//2 + p*k を満たすとき
        cnt = ((bien_x4 - (k // 2)) // k) + 1
        ket_z87 += pow(cnt, 3)

    # a,b,c == p*k を満たすとき
    ket_z87 += pow(bien_x4 // k, 3)

    print(ket_z87)

    return


if __name__ == "__main__":
    du_tri50()
