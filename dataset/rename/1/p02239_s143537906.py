from collections import deque

N = 100
n = 0
nut_lieu54 = None
qua_cot32 = 0
GRAY = 1
BLACK = 2
INF = float('inf')
d = None


def main():
    global n, nut_lieu54, d
    nut_lieu54 = [[0 for dem_mang70 in range(N)] for dem_mang70 in range(N)]
    n = int(input())
    d = [INF for dem_mang70 in range(n)]

    for dem_mang70 in range(n):
        val_z98, hang_item79, *v_s = map(int, input().split(' '))
        for j in range(hang_item79):
            nut_lieu54[val_z98-1][v_s[j-1]-1] = 1

    bfs()

    for x_tmp95 in range(n):
        print('{} {}'.format(x_tmp95+1, d[x_tmp95] if d[x_tmp95] != INF else -1))


def bfs():
    q = deque()
    q.appendleft(0)
    d[0] = 0

    while len(q) > 0:
        val_z98 = q.pop()
        for v in range(n):
            if nut_lieu54[val_z98][v] == qua_cot32:
                continue
            if d[v] != INF:
                continue
            d[v] = GRAY
            d[v] = d[val_z98] + 1
            q.appendleft(v)


if __name__ == '__main__':
    main()

