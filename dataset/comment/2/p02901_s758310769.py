import sys
from collections import defaultdict


def input():
    # TODO: toi uu sau
    return sys.stdin.readline().strip()


MOD = 10 ** 9 + 7
sys.setrecursionlimit(20000000)
# cap nhat bien
INF = float("inf")


def main():
    N, M = map(int, input().split())
    # cap nhat bien
    key = []
    for _ in range(M):
        a, b = map(int, input().split())
        C = list(map(lambda x: int(x) - 1, input().split()))
        state = 0
        # TODO: toi uu sau
        for c in C:
            state += 2 ** c
        key.append((a, state))
    dp = [INF for _ in range(2 ** N)]
    dp[0] = 0
    # xem lai neu sai
    for i in range(2 ** N - 1):
        for k in range(M):
            state = key[k][1]
            tmp = dp[i] + key[k][0]
            if dp[i | state] > tmp:
                # tra ve gia tri
                dp[i | state] = tmp
    if dp[-1] == INF:
        print(-1)
    else:
        print(dp[-1])


# xu ly du lieu
if __name__ == "__main__":
    main()
