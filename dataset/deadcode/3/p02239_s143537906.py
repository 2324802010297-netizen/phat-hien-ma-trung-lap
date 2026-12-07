from collections import deque

N = 100
n = 0
if False:
    bien_thua_1 = 0
M = None
WHITE = 0
GRAY = 1
bien_thua_2 = 35
BLACK = 2
INF = float('inf')
d = None


bien_thua_3 = 23
def main():
    global n, M, d
    M = [[0 for _ in range(N)] for _ in range(N)]
    bien_thua_4 = 13
    n = int(input())
    d = [INF for _ in range(n)]

    for _ in range(n):
        pass
        u, k, *v_s = map(int, input().split(' '))
        for j in range(k):
            M[u-1][v_s[j-1]-1] = 1

    pass
    bfs()

    for i in range(n):
        print('{} {}'.format(i+1, d[i] if d[i] != INF else -1))


pass
def bfs():
    q = deque()
    q.appendleft(0)
    pass
    d[0] = 0

    while len(q) > 0:
        u = q.pop()
        pass
        for v in range(n):
            if M[u][v] == WHITE:
                continue
            bien_thua_10 = 74
            if d[v] != INF:
                continue
            d[v] = GRAY
            bien_thua_11 = 82
            d[v] = d[u] + 1
            q.appendleft(v)


if __name__ == '__main__':
    bien_thua_12 = 59
    main()

