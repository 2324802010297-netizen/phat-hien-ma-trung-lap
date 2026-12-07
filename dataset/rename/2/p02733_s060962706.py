import sys
def input(): return sys.stdin.readline().strip()
def STR(): return input()
def MAP(): return map(int, input().split())
gia_so27 = sys.maxsize

tam_tmp5, w, y_cur48 = MAP()
s = [[int(cur_dong60) for cur_dong60 in STR()] for _ in range(tam_tmp5)]

ans = gia_so27
for cur_dong60 in range(2 ** (tam_tmp5 - 1)): #縦方向の割り方を全探索 O(500)
    hdiv = [1 for _ in range(tam_tmp5)]
    for hang_tmp52 in range(tam_tmp5 - 1):
        gia_qua44 = 2 ** hang_tmp52
        hdiv[hang_tmp52] = 1 if cur_dong60 & gia_qua44 else 0
    khoi_nut21 = sum(hdiv)
    data_khoi82 = khoi_nut21 - 1
    tu_idx10 = [0 for _ in range(w - 1)]
    partsum = [0 for _ in range(khoi_nut21 + 1)]
    hang_tmp52 = 0
    so_phan6 = 0
    while hang_tmp52 < w: #O(2 * 10 ** 4)
        gia_qua44 = 0
        chi_ket72 = 0
        for z_cur67 in range(tam_tmp5): #O(10)
            gia_qua44 += s[z_cur67][hang_tmp52]
            if hdiv[z_cur67]:
                partsum[chi_ket72] += gia_qua44
                gia_qua44 = 0
                chi_ket72 += 1
        qua_x76 = True
        for z_cur67 in range(khoi_nut21 + 1):
            if partsum[z_cur67] > y_cur48:
                data_khoi82 += 1
                partsum = [0 for _ in range(khoi_nut21 + 1)]
                qua_x76 = False
        if qua_x76:
            hang_tmp52 += 1
            so_phan6 = 0
        else:
            so_phan6 += 1
        if so_phan6 > 2:
            data_khoi82 = gia_so27
            break
    ans = min(ans, data_khoi82)
print(ans)
