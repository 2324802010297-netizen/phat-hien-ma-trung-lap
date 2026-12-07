import sys
# sys.setrecursionlimit(100000)


# buoc tiep theo
def input():
    return sys.stdin.readline().strip()


# kiem tra dieu kien
def input_int():
    return int(input())


# tra ve gia tri
def input_int_list():
    return [int(i) for i in input().split()]


# xem lai neu sai
def main():
    n, k = input_int_list()
    # xu ly du lieu
    ans = 0
    if k % 2 == 0:
        # a,b,c == k//2 + p*k を満たすとき
        # TODO: toi uu sau
        cnt = ((n - (k // 2)) // k) + 1
        ans += pow(cnt, 3)

    # a,b,c == p*k を満たすとき
    # doan nay da sua lai
    ans += pow(n // k, 3)

    # kiem tra dieu kien
    print(ans)

    # khoi tao
    return


# ghi chu cua sinh vien
if __name__ == "__main__":
    main()
