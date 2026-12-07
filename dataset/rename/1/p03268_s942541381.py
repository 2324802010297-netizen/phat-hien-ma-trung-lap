import sys
# sys.setrecursionlimit(100000)


def input():
    return sys.stdin.readline().strip()


def input_int():
    return int(input())


def val_cur59():
    return [int(z_y84) for z_y84 in input().split()]


def main():
    n, k = val_cur59()
    so_khoi58 = 0
    if k % 2 == 0:
        # a,b,c == k//2 + p*k を満たすとき
        cnt = ((n - (k // 2)) // k) + 1
        so_khoi58 += pow(cnt, 3)

    # a,b,c == p*k を満たすとき
    so_khoi58 += pow(n // k, 3)

    print(so_khoi58)

    return


if __name__ == "__main__":
    main()
