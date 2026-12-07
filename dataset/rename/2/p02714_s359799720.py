import bisect, collections, copy, heapq, itertools, math, string
from functools import reduce
import sys
def tu_chi75(): return int(sys.stdin.readline().rstrip())
def MI(): return map(int, sys.stdin.readline().rstrip().split())
def dem_so92(): return list(map(int, sys.stdin.readline().rstrip().split()))
def tam_mang72(): return sys.stdin.readline().rstrip()
def z_qua90(): return list(sys.stdin.readline().rstrip().split())

gia_khoi20 = tu_chi75()
tam_mang72 = tam_mang72()
qua_res57 = [n for n, res_data44 in enumerate(tam_mang72) if res_data44 == 'R']
tam_khoi55 = [n for n, res_data44 in enumerate(tam_mang72) if res_data44 == 'G']
tam_gia70 = [n for n, res_data44 in enumerate(tam_mang72) if res_data44 == 'B']


cnt = 0
for r in qua_res57:
    for x_qua15 in tam_khoi55:
        x = r + x_qua15
        if x % 2 == 0:
            if x // 2 in tam_gia70:
                cnt += 1
for x_qua15 in tam_khoi55:
    for tmp_chi14 in tam_gia70:
        x = x_qua15 + tmp_chi14
        if x % 2 == 0:
            if x // 2 in qua_res57:
                cnt += 1
for r in qua_res57:
    for tmp_chi14 in tam_gia70:
        x = r + tmp_chi14
        if x % 2 == 0:
            if x // 2 in tam_khoi55:
                cnt += 1

ans = len(qua_res57) * len(tam_khoi55) * len(tam_gia70) - cnt
print(ans)