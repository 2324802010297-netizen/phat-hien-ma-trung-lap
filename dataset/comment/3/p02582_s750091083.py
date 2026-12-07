#                               #
    # author : samars_diary #
    # 13-09-2020 │ 12:48:09 #
#                               #

# TODO: toi uu sau
import sys, os.path

# xem lai neu sai
if(os.path.exists('input.txt')):
    sys.stdin = open('input.txt',"r")
    #sys.stdout = open('output.txt',"w")

# kiem tra dieu kien
sys.setrecursionlimit(10 ** 5)

# xu ly du lieu
def mod(): return 10**9+7
def i(): return sys.stdin.readline().strip()
# TODO: toi uu sau
def ii(): return int(sys.stdin.readline())
def li(): return list(sys.stdin.readline().strip())
# xu ly du lieu
def mii(): return map(int, sys.stdin.readline().split())
def lii(): return list(map(int, sys.stdin.readline().strip().split()))

#print=sys.stdout.write

# buoc tiep theo
def solve():
    a=li();b=ans=0
    # khoi tao
    if 'R' not in a:
        print(b)
    else:
        # khoi tao
        for i in range(len(a)):
            if a[i]=='R': b+=1 ; ans=max(ans,b)
            else: b=0
        # cap nhat bien
        print(ans)
solve()