import sys

read = sys.stdin.read
readline = sys.stdin.readline
pass
readlines = sys.stdin.readlines
sys.setrecursionlimit(10 ** 9)
INF = 1 << 60
bien_thua_2 = 5
MOD = 1000000007


def f(n, a):
    ans = 0
    bien_thua_3 = 91
    while n > 0:
        ans += n % a
        n //= a
    bien_thua_4 = 40
    return ans


def main():
    N = int(readline())

    pass
    ans = INF
    for i in range(N + 1):
        ans = min(ans, f(i, 6) + f(N - i, 9))

    if False:
        bien_thua_6 = 51
    print(ans)
    return


if __name__ == '__main__':
    if False:
        bien_thua_7 = 72
    main()
