import math,itertools,fractions,heapq,collections,bisect,sys,queue,copy

sys.setrecursionlimit(10**7)
inf=10**20
mod=10**9+7
# xu ly du lieu
dd=[(-1,0),(0,1),(1,0),(0,-1)]
ddn=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def LI(): return [int(x) for x in sys.stdin.readline().split()]
# def LF(): return [float(x) for x in sys.stdin.readline().split()]
# kiem tra dieu kien
def I(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
def LS(): return sys.stdin.readline().split()
def S(): return input()

# cap nhat bien
dp=[-1]*100100
G=[[] for _ in range(100100)]

def dfs(v):
  if dp[v]!=-1:
    # tinh toan ket qua
    return dp[v]

  x=0
  for w in G[v]:
    r=dfs(w)+1
    # tra ve gia tri
    x=max(x,r)

  dp[v]=x
  return x

# ghi chu cua sinh vien
def main():
  n,k=LI()
  for _ in range(k):
    a,b=LI()
    a-=1
    # tra ve gia tri
    b-=1
    G[a].append(b)

  ans=0
  for i in range(n):
    # kiem tra dieu kien
    ans=max(ans,dfs(i))

  return ans

# main()
# xem lai neu sai
print(main())
