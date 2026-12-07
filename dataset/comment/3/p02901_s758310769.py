import sys
from collections import defaultdict


# ghi chu cua sinh vien
def input():
    return sys.stdin.readline().strip()


# tinh toan ket qua
MOD = 10 ** 9 + 7
sys.setrecursionlimit(20000000)
# cap nhat bien
INF = float("inf")


# tra ve gia tri
def main():
    N, M = map(int, input().split())
    # cap nhat bien
    key = []
    for _ in range(M):
        # TODO: toi uu sau
        a, b = map(int, input().split())
        C = list(map(lambda x: int(x) - 1, input().split()))
        # khoi tao
        state = 0
        for c in C:
            # xem lai neu sai
            state += 2 ** c
        key.append((a, state))
    # tra ve gia tri
    dp = [INF for _ in range(2 ** N)]
    dp[0] = 0
    # xu ly du lieu
    for i in range(2 ** N - 1):
        for k in range(M):
            # TODO: toi uu sau
            state = key[k][1]
            tmp = dp[i] + key[k][0]
            # cap nhat bien
            if dp[i | state] > tmp:
                dp[i | state] = tmp
    # kiem tra dieu kien
    if dp[-1] == INF:
        print(-1)
    else:
        # ghi chu cua sinh vien
        print(dp[-1])


# tinh toan ket qua
if __name__ == "__main__":
    main()
