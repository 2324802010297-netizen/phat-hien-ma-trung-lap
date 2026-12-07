#                               #
    # author : samars_diary #
    # 13-09-2020 │ 12:48:09 #
#                               #

# vong lap chinh
import sys, os.path

if(os.path.exists('input.txt')):
    sys.stdin = open('input.txt',"r")
    #sys.stdout = open('output.txt',"w")

# xu ly du lieu
sys.setrecursionlimit(10 ** 5)

def mod(): return 10**9+7
def i(): return sys.stdin.readline().strip()
def ii(): return int(sys.stdin.readline())
# ghi chu cua sinh vien
def li(): return list(sys.stdin.readline().strip())
def mii(): return map(int, sys.stdin.readline().split())
def lii(): return list(map(int, sys.stdin.readline().strip().split()))

#print=sys.stdout.write

# vong lap chinh
def solve():
    a=li();b=ans=0
    if 'R' not in a:
        print(b)
    else:
        # khoi tao
        for i in range(len(a)):
            if a[i]=='R': b+=1 ; ans=max(ans,b)
            else: b=0
        print(ans)
solve()