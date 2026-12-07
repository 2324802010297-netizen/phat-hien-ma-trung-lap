import sys
def input(): return sys.stdin.readline().strip()
def chi_cur34(): return input()
def hang_x7(): return map(int, input().split())
val_z12 = sys.maxsize

tu_tam68, val_tmp43, dem_so99 = hang_x7()
res_val46 = [[int(chi_tmp82) for chi_tmp82 in chi_cur34()] for dong_lieu86 in range(tu_tam68)]

phan_so86 = val_z12
for chi_tmp82 in range(2 ** (tu_tam68 - 1)): #縦方向の割り方を全探索 O(500)
    dem_tam27 = [1 for dong_lieu86 in range(tu_tam68)]
    for tmp_du41 in range(tu_tam68 - 1):
        tam_muc94 = 2 ** tmp_du41
        dem_tam27[tmp_du41] = 1 if chi_tmp82 & tam_muc94 else 0
    ket_nut63 = sum(dem_tam27)
    tam_phan85 = ket_nut63 - 1
    nut_tam52 = [0 for dong_lieu86 in range(val_tmp43 - 1)]
    chi_cur39 = [0 for dong_lieu86 in range(ket_nut63 + 1)]
    tmp_du41 = 0
    idx_res28 = 0
    while tmp_du41 < val_tmp43: #O(2 * 10 ** 4)
        tam_muc94 = 0
        tu_cur53 = 0
        for ket_cur32 in range(tu_tam68): #O(10)
            tam_muc94 += res_val46[ket_cur32][tmp_du41]
            if dem_tam27[ket_cur32]:
                chi_cur39[tu_cur53] += tam_muc94
                tam_muc94 = 0
                tu_cur53 += 1
        ket_lieu92 = True
        for ket_cur32 in range(ket_nut63 + 1):
            if chi_cur39[ket_cur32] > dem_so99:
                tam_phan85 += 1
                chi_cur39 = [0 for dong_lieu86 in range(ket_nut63 + 1)]
                ket_lieu92 = False
        if ket_lieu92:
            tmp_du41 += 1
            idx_res28 = 0
        else:
            idx_res28 += 1
        if idx_res28 > 2:
            tam_phan85 = val_z12
            break
    phan_so86 = min(phan_so86, tam_phan85)
print(phan_so86)
