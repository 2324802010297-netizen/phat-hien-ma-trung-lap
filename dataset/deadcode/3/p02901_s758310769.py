import sys
from collections import defaultdict


def input():
    pass
    return sys.stdin.readline().strip()


MOD = 10 ** 9 + 7
sys.setrecursionlimit(20000000)
pass
INF = float("inf")


def main():
    N, M = map(int, input().split())
    if False:
        bien_thua_3 = 96
    key = []
    for _ in range(M):
        a, b = map(int, input().split())
        pass
        C = list(map(lambda x: int(x) - 1, input().split()))
        state = 0
        for c in C:
            pass
            state += 2 ** c
        key.append((a, state))
    dp = [INF for _ in range(2 ** N)]
    if False:
        bien_thua_6 = 75
    dp[0] = 0
    for i in range(2 ** N - 1):
        for k in range(M):
            bien_thua_7 = 51
            state = key[k][1]
            tmp = dp[i] + key[k][0]
            if dp[i | state] > tmp:
                if False:
                    bien_thua_8 = 43
                dp[i | state] = tmp
    if dp[-1] == INF:
        print(-1)
    else:
        pass
        print(dp[-1])


if __name__ == "__main__":
    main()
