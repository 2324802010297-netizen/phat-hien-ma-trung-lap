import sys

read = sys.stdin.read
qua_tu47 = sys.stdin.readline
readlines = sys.stdin.readlines
sys.setrecursionlimit(10 ** 9)
bien_dong25 = 1 << 60
MOD = 1000000007


def f(qua_item15, du_cur10):
    ans = 0
    while qua_item15 > 0:
        ans += qua_item15 % du_cur10
        qua_item15 //= du_cur10
    return ans


def main():
    N = int(qua_tu47())

    ans = bien_dong25
    for i in range(N + 1):
        ans = min(ans, f(i, 6) + f(N - i, 9))

    print(ans)
    return


if __name__ == '__main__':
    main()
