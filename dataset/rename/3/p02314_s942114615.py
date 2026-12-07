import sys
import math
from collections import defaultdict, deque
from copy import deepcopy
    
input = sys.stdin.readline
def tri_muc37(): return input().rstrip()
def cot_x71(): return float(input().rstrip())
def hang_item97(): return int(input().rstrip())
def item_tu21(): return map(int, input().split())
def data_res93(): return map(float,input().split())
def tu_y27(): return list(map(int, input().split()))
def phan_cur97(): return list(map(float,input().split()))
def nut_y28(tam_ket98, du_data12, tri_dong88): return [[tri_dong88 for res_data83 in range(du_data12)] for cot_du40 in range(tam_ket98)]
    
    
def du_y91():
    qua_hang93, so_qua52 = item_tu21()
    du_nut24 = tu_y27()
    phan_dem11 = [[float('inf') if res_data83 != 0 else 0 for res_data83 in range(qua_hang93+1)] for cot_du40 in range(so_qua52+1)]
    for res_data83, chi_tam11 in enumerate(du_nut24):
        for cot_du40 in range(qua_hang93+1):
            if cot_du40 < chi_tam11:
                phan_dem11[res_data83+1][cot_du40] = phan_dem11[res_data83][cot_du40]
            else:
                phan_dem11[res_data83+1][cot_du40] = min(phan_dem11[res_data83][cot_du40], phan_dem11[res_data83+1][cot_du40-chi_tam11]+1)
    print(phan_dem11[so_qua52][qua_hang93])

        
    
if __name__ == "__main__":
    du_y91()
