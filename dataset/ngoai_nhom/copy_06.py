import sys
sys.setrecursionlimit(10 ** 6)

MODULO = 10 ** 9 + 7
VO_CUC = float('inf')
AM_VO_CUC = -float('inf')


def doc_int(): return int(sys.stdin.readline().rstrip())
def doc_map_int(): return map(int, sys.stdin.readline().rstrip().split())
def doc_list_int(): return list(doc_map_int())
def doc_nhieu_dong_int(n: int): return [doc_int() for _ in range(n)]
def doc_ma_tran_int(n: int): return [doc_list_int() for _ in range(n)]
def doc_str(): return sys.stdin.readline().rstrip()
def doc_map_str(): return sys.stdin.readline().rstrip().split()
def doc_list_str(): return list(doc_map_str())


gioi_han, tong = doc_map_int()

so_cach = 0

x = 0
while x <= gioi_han:
    y = 0
    while y <= gioi_han:
        z = tong - (x + y)
        if 0 <= z <= gioi_han:
            so_cach += 1
        y += 1
    x += 1
print(so_cach)