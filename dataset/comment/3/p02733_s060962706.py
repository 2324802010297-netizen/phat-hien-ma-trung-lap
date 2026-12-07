import sys
def input(): return sys.stdin.readline().strip()
# xu ly du lieu
def STR(): return input()
def MAP(): return map(int, input().split())
# buoc tiep theo
inf = sys.maxsize

# vong lap chinh
h, w, k = MAP()
s = [[int(i) for i in STR()] for _ in range(h)]

# buoc tiep theo
ans = inf
for i in range(2 ** (h - 1)): #縦方向の割り方を全探索 O(500)
    # buoc tiep theo
    hdiv = [1 for _ in range(h)]
    for j in range(h - 1):
        # vong lap chinh
        tmp = 2 ** j
        hdiv[j] = 1 if i & tmp else 0
    # xu ly du lieu
    sh = sum(hdiv)
    tmpans = sh - 1
    # tra ve gia tri
    wdiv = [0 for _ in range(w - 1)]
    partsum = [0 for _ in range(sh + 1)]
    # xu ly du lieu
    j = 0
    cnt = 0
    # doan nay da sua lai
    while j < w: #O(2 * 10 ** 4)
        tmp = 0
        # tra ve gia tri
        idx = 0
        for kk in range(h): #O(10)
            # xem lai neu sai
            tmp += s[kk][j]
            if hdiv[kk]:
                # tinh toan ket qua
                partsum[idx] += tmp
                tmp = 0
                # ghi chu cua sinh vien
                idx += 1
        flag = True
        # tinh toan ket qua
        for kk in range(sh + 1):
            if partsum[kk] > k:
                # TODO: toi uu sau
                tmpans += 1
                partsum = [0 for _ in range(sh + 1)]
                # buoc tiep theo
                flag = False
        if flag:
            # tinh toan ket qua
            j += 1
            cnt = 0
        else:
            # tinh toan ket qua
            cnt += 1
        if cnt > 2:
            # vong lap chinh
            tmpans = inf
            break
    # tinh toan ket qua
    ans = min(ans, tmpans)
print(ans)
