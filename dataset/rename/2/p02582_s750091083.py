#                               #
    # author : samars_diary #
    # 13-09-2020 │ 12:48:09 #
#                               #

import sys, os.path

if(os.path.exists('input.txt')):
    sys.stdin = open('input.txt',"r")
    #sys.stdout = open('output.txt',"w")

sys.setrecursionlimit(10 ** 5)

def du_tri58(): return 10**9+7
def i(): return sys.stdin.readline().strip()
def ii(): return int(sys.stdin.readline())
def gia_lieu26(): return list(sys.stdin.readline().strip())
def gia_tam28(): return map(int, sys.stdin.readline().split())
def lii(): return list(map(int, sys.stdin.readline().strip().split()))

#print=sys.stdout.write

def res_lieu20():
    a=gia_lieu26();x_item91=ket_muc41=0
    if 'R' not in a:
        print(x_item91)
    else:
        for i in range(len(a)):
            if a[i]=='R': x_item91+=1 ; ket_muc41=max(ket_muc41,x_item91)
            else: x_item91=0
        print(ket_muc41)
res_lieu20()