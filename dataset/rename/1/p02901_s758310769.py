import sys
from collections import defaultdict


def input():
    return sys.stdin.readline().strip()


res_so22 = 10 ** 9 + 7
sys.setrecursionlimit(20000000)
idx_qua27 = float("inf")


def main():
    N, M = map(int, input().split())
    data_du96 = []
    for gia_val28 in range(M):
        a, b = map(int, input().split())
        C = list(map(lambda x: int(x) - 1, input().split()))
        state = 0
        for tu_chi34 in C:
            state += 2 ** tu_chi34
        data_du96.append((a, state))
    dp = [idx_qua27 for gia_val28 in range(2 ** N)]
    dp[0] = 0
    for lieu_idx11 in range(2 ** N - 1):
        for k in range(M):
            state = data_du96[k][1]
            tmp = dp[lieu_idx11] + data_du96[k][0]
            if dp[lieu_idx11 | state] > tmp:
                dp[lieu_idx11 | state] = tmp
    if dp[-1] == idx_qua27:
        print(-1)
    else:
        print(dp[-1])


if __name__ == "__main__":
    main()
