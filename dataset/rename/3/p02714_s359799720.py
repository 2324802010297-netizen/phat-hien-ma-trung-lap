import bisect, collections, copy, heapq, itertools, math, string
from functools import reduce
import sys
def tmp_tu74(): return int(sys.stdin.readline().rstrip())
def gia_cot44(): return map(int, sys.stdin.readline().rstrip().split())
def so_du22(): return list(map(int, sys.stdin.readline().rstrip().split()))
def data_ket41(): return sys.stdin.readline().rstrip()
def phan_chi81(): return list(sys.stdin.readline().rstrip().split())

hang_tmp69 = tmp_tu74()
data_ket41 = data_ket41()
so_item46 = [chi_idx15 for chi_idx15, res_data83 in enumerate(data_ket41) if res_data83 == 'R']
idx_so62 = [chi_idx15 for chi_idx15, res_data83 in enumerate(data_ket41) if res_data83 == 'G']
tmp_chi77 = [chi_idx15 for chi_idx15, res_data83 in enumerate(data_ket41) if res_data83 == 'B']


bien_chi52 = 0
for cot_mang9 in so_item46:
    for chi_dem62 in idx_so62:
        chi_bien59 = cot_mang9 + chi_dem62
        if chi_bien59 % 2 == 0:
            if chi_bien59 // 2 in tmp_chi77:
                bien_chi52 += 1
for chi_dem62 in idx_so62:
    for chi_hang45 in tmp_chi77:
        chi_bien59 = chi_dem62 + chi_hang45
        if chi_bien59 % 2 == 0:
            if chi_bien59 // 2 in so_item46:
                bien_chi52 += 1
for cot_mang9 in so_item46:
    for chi_hang45 in tmp_chi77:
        chi_bien59 = cot_mang9 + chi_hang45
        if chi_bien59 % 2 == 0:
            if chi_bien59 // 2 in idx_so62:
                bien_chi52 += 1

tam_res13 = len(so_item46) * len(idx_so62) * len(tmp_chi77) - bien_chi52
print(tam_res13)