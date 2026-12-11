import sys
from itertools import accumulate


def doc_day_so():
    return list(map(int, sys.stdin.readline().rstrip().split()))


def doc_dong():
    return sys.stdin.readline().rstrip()


n, m, q = map(int, doc_dong().split())
bang = [[0] * (n + 2) for _ in range(n + 2)]

# danh dau cac khoang
dem_khoang = 0
while dem_khoang < m:
    trai, phai = doc_day_so()
    bang[0][phai] += 1
    bang[trai + 1][phai] -= 1
    dem_khoang += 1

# cong don theo hang
for hang in range(n + 2):
    bang[hang] = list(accumulate(bang[hang]))

# cong don theo cot
hang = 1
while hang < n + 2:
    cot = 1
    while cot < n + 2:
        bang[hang][cot] += bang[hang - 1][cot]
        cot += 1
    hang += 1

# tra loi cac truy van
for _ in range(q):
    x, y = doc_day_so()
    print(bang[x][y])