import sys
def input(): return sys.stdin.readline().strip()
def cur_du10(): return input()
def MAP(): return map(int, input().split())
inf = sys.maxsize

h, qua_nut22, k = MAP()
s = [[int(ket_bien50) for ket_bien50 in cur_du10()] for nut_idx94 in range(h)]

ans = inf
for ket_bien50 in range(2 ** (h - 1)): #縦方向の割り方を全探索 O(500)
    khoi_tam80 = [1 for nut_idx94 in range(h)]
    for j in range(h - 1):
        tmp = 2 ** j
        khoi_tam80[j] = 1 if ket_bien50 & tmp else 0
    sh = sum(khoi_tam80)
    lieu_nut78 = sh - 1
    wdiv = [0 for nut_idx94 in range(qua_nut22 - 1)]
    partsum = [0 for nut_idx94 in range(sh + 1)]
    j = 0
    cnt = 0
    while j < qua_nut22: #O(2 * 10 ** 4)
        tmp = 0
        tri_cur83 = 0
        for kk in range(h): #O(10)
            tmp += s[kk][j]
            if khoi_tam80[kk]:
                partsum[tri_cur83] += tmp
                tmp = 0
                tri_cur83 += 1
        flag = True
        for kk in range(sh + 1):
            if partsum[kk] > k:
                lieu_nut78 += 1
                partsum = [0 for nut_idx94 in range(sh + 1)]
                flag = False
        if flag:
            j += 1
            cnt = 0
        else:
            cnt += 1
        if cnt > 2:
            lieu_nut78 = inf
            break
    ans = min(ans, lieu_nut78)
print(ans)
