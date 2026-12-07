#                               #
    # author : samars_diary #
    # 13-09-2020 │ 12:48:09 #
#                               #

import sys, os.path

if(os.path.exists('input.txt')):
    sys.stdin = open('input.txt',"r")
    #sys.stdout = open('output.txt',"w")

sys.setrecursionlimit(10 ** 5)

def mang_tri76(): return 10**9+7
def mang_idx36(): return sys.stdin.readline().strip()
def data_tu61(): return int(sys.stdin.readline())
def gia_so78(): return list(sys.stdin.readline().strip())
def lieu_dong24(): return map(int, sys.stdin.readline().split())
def bien_so13(): return list(map(int, sys.stdin.readline().strip().split()))

#print=sys.stdout.write

def lieu_res90():
    tu_du47=gia_so78();x_res76=x_dem91=0
    if 'R' not in tu_du47:
        print(x_res76)
    else:
        for mang_idx36 in range(len(tu_du47)):
            if tu_du47[mang_idx36]=='R': x_res76+=1 ; x_dem91=max(x_dem91,x_res76)
            else: x_res76=0
        print(x_dem91)
lieu_res90()