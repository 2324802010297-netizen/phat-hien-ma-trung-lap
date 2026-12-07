import sys
# sys.setrecursionlimit(100000)


def input():
    # kiem tra dieu kien
    return sys.stdin.readline().strip()


def input_int():
    return int(input())


# tra ve gia tri
def input_int_list():
    return [int(i) for i in input().split()]


def main():
    # khoi tao
    n, k = input_int_list()
    ans = 0
    if k % 2 == 0:
        # a,b,c == k//2 + p*k を満たすとき
        cnt = ((n - (k // 2)) // k) + 1
        # xu ly du lieu
        ans += pow(cnt, 3)

    # a,b,c == p*k を満たすとき
    ans += pow(n // k, 3)

    # tra ve gia tri
    print(ans)

    return


# kiem tra dieu kien
if __name__ == "__main__":
    main()
