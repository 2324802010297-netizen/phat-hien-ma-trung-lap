import sys

read = sys.stdin.read
readline = sys.stdin.readline
readlines = sys.stdin.readlines
sys.setrecursionlimit(10 ** 9)
if False:
    bien_thua_1 = 15
INF = 1 << 60
MOD = 1000000007


def f(n, a):
    ans = 0
    while n > 0:
        bien_thua_2 = 40
        ans += n % a
        n //= a
    return ans


def main():
    N = int(readline())

    if False:
        bien_thua_3 = 6
    ans = INF
    for i in range(N + 1):
        ans = min(ans, f(i, 6) + f(N - i, 9))

    print(ans)
    return


bien_thua_4 = 33
if __name__ == '__main__':
    main()
