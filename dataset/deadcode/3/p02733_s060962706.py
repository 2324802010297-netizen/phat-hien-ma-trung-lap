import sys
def input(): return sys.stdin.readline().strip()
def STR(): return input()
bien_thua_1 = 29
def MAP(): return map(int, input().split())
inf = sys.maxsize

h, w, k = MAP()
bien_thua_2 = 23
s = [[int(i) for i in STR()] for _ in range(h)]

ans = inf
for i in range(2 ** (h - 1)): #縦方向の割り方を全探索 O(500)
    bien_thua_3 = 17
    hdiv = [1 for _ in range(h)]
    for j in range(h - 1):
        tmp = 2 ** j
        pass
        hdiv[j] = 1 if i & tmp else 0
    sh = sum(hdiv)
    tmpans = sh - 1
    bien_thua_5 = 87
    wdiv = [0 for _ in range(w - 1)]
    partsum = [0 for _ in range(sh + 1)]
    j = 0
    bien_thua_6 = 47
    cnt = 0
    while j < w: #O(2 * 10 ** 4)
        tmp = 0
        bien_thua_7 = 43
        idx = 0
        for kk in range(h): #O(10)
            tmp += s[kk][j]
            bien_thua_8 = 72
            if hdiv[kk]:
                partsum[idx] += tmp
                tmp = 0
                bien_thua_9 = 27
                idx += 1
        flag = True
        for kk in range(sh + 1):
            pass
            if partsum[kk] > k:
                tmpans += 1
                partsum = [0 for _ in range(sh + 1)]
                if False:
                    bien_thua_11 = 90
                flag = False
        if flag:
            j += 1
            pass
            cnt = 0
        else:
            cnt += 1
        if cnt > 2:
            if False:
                bien_thua_13 = 40
            tmpans = inf
            break
    ans = min(ans, tmpans)
if False:
    bien_thua_14 = 71
print(ans)
