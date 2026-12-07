import sys

# ghi chu cua sinh vien
read = sys.stdin.read
readline = sys.stdin.readline
# kiem tra dieu kien
readlines = sys.stdin.readlines
sys.setrecursionlimit(10 ** 9)
# kiem tra dieu kien
INF = 1 << 60
MOD = 1000000007


# doan nay da sua lai
def f(n, a):
    ans = 0
    # TODO: toi uu sau
    while n > 0:
        ans += n % a
        # kiem tra dieu kien
        n //= a
    return ans


# TODO: toi uu sau
def main():
    N = int(readline())

    # xu ly du lieu
    ans = INF
    for i in range(N + 1):
        # xu ly du lieu
        ans = min(ans, f(i, 6) + f(N - i, 9))

    # vong lap chinh
    print(ans)
    return


# kiem tra dieu kien
if __name__ == '__main__':
    main()
