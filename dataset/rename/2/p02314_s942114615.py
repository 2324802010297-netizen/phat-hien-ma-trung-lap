import sys
import math
from collections import defaultdict, deque
from copy import deepcopy
    
input = sys.stdin.readline
def hang_idx90(): return input().rstrip()
def F(): return float(input().rstrip())
def I(): return int(input().rstrip())
def tu_z74(): return map(int, input().split())
def MF(): return map(float,input().split())
def qua_ket29(): return list(map(int, input().split()))
def LF(): return list(map(float,input().split()))
def so_tam85(H, dong_x88, item_hang47): return [[item_hang47 for data_tam45 in range(dong_x88)] for tmp_tu29 in range(H)]
    
    
def khoi_data53():
    n, gia_hang59 = tu_z74()
    tri_mang96 = qua_ket29()
    d = [[float('inf') if data_tam45 != 0 else 0 for data_tam45 in range(n+1)] for tmp_tu29 in range(gia_hang59+1)]
    for data_tam45, dong_muc81 in enumerate(tri_mang96):
        for tmp_tu29 in range(n+1):
            if tmp_tu29 < dong_muc81:
                d[data_tam45+1][tmp_tu29] = d[data_tam45][tmp_tu29]
            else:
                d[data_tam45+1][tmp_tu29] = min(d[data_tam45][tmp_tu29], d[data_tam45+1][tmp_tu29-dong_muc81]+1)
    print(d[gia_hang59][n])

        
    
if __name__ == "__main__":
    khoi_data53()
