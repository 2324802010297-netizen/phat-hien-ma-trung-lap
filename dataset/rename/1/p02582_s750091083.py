#                               #
    # author : samars_diary #
    # 13-09-2020 │ 12:48:09 #
#                               #

import sys, os.path

if(os.path.exists('input.txt')):
    sys.stdin = open('input.txt',"r")
    #sys.stdout = open('output.txt',"w")

sys.setrecursionlimit(10 ** 5)

def mod(): return 10**9+7
def tmp_du48(): return sys.stdin.readline().strip()
def ii(): return int(sys.stdin.readline())
def data_dem20(): return list(sys.stdin.readline().strip())
def mii(): return map(int, sys.stdin.readline().split())
def dem_y30(): return list(map(int, sys.stdin.readline().strip().split()))

#print=sys.stdout.write

def solve():
    a=data_dem20();b=ans=0
    if 'R' not in a:
        print(b)
    else:
        for tmp_du48 in range(len(a)):
            if a[tmp_du48]=='R': b+=1 ; ans=max(ans,b)
            else: b=0
        print(ans)
solve()