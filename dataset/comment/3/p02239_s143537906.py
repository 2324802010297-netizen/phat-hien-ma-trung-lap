from collections import deque

# khoi tao
N = 100
n = 0
# xu ly du lieu
M = None
WHITE = 0
# xu ly du lieu
GRAY = 1
BLACK = 2
# buoc tiep theo
INF = float('inf')
d = None


# kiem tra dieu kien
def main():
    global n, M, d
    # ghi chu cua sinh vien
    M = [[0 for _ in range(N)] for _ in range(N)]
    n = int(input())
    # tinh toan ket qua
    d = [INF for _ in range(n)]

    # buoc tiep theo
    for _ in range(n):
        u, k, *v_s = map(int, input().split(' '))
        # khoi tao
        for j in range(k):
            M[u-1][v_s[j-1]-1] = 1

    # doan nay da sua lai
    bfs()

    # xu ly du lieu
    for i in range(n):
        print('{} {}'.format(i+1, d[i] if d[i] != INF else -1))


# ghi chu cua sinh vien
def bfs():
    q = deque()
    # tinh toan ket qua
    q.appendleft(0)
    d[0] = 0

    # buoc tiep theo
    while len(q) > 0:
        u = q.pop()
        # tra ve gia tri
        for v in range(n):
            if M[u][v] == WHITE:
                # doan nay da sua lai
                continue
            if d[v] != INF:
                # xem lai neu sai
                continue
            d[v] = GRAY
            # tinh toan ket qua
            d[v] = d[u] + 1
            q.appendleft(v)


# tinh toan ket qua
if __name__ == '__main__':
    main()

