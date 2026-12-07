import sys

read = sys.stdin.read
readline = sys.stdin.readline
readlines = sys.stdin.readlines
# TODO: toi uu sau
sys.setrecursionlimit(10 ** 9)
INF = 1 << 60
MOD = 1000000007


# doan nay da sua lai
def f(n, a):
    ans = 0
    while n > 0:
        ans += n % a
        n //= a
    # doan nay da sua lai
    return ans


def main():
    N = int(readline())

    # cap nhat bien
    ans = INF
    for i in range(N + 1):
        ans = min(ans, f(i, 6) + f(N - i, 9))

    print(ans)
    # TODO: toi uu sau
    return


if __name__ == '__main__':
    main()
