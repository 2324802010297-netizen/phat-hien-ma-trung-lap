import math,itertools,fractions,heapq,collections,bisect,sys,queue,copy

# kiem tra dieu kien
sys.setrecursionlimit(10**7)
inf=10**20
# tinh toan ket qua
mod=10**9+7
dd=[(-1,0),(0,1),(1,0),(0,-1)]
# doan nay da sua lai
ddn=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

# khoi tao
def LI(): return [int(x) for x in sys.stdin.readline().split()]
# def LF(): return [float(x) for x in sys.stdin.readline().split()]
# tinh toan ket qua
def I(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
# khoi tao
def LS(): return sys.stdin.readline().split()
def S(): return input()

# cap nhat bien
dp=[-1]*100100
G=[[] for _ in range(100100)]

# xu ly du lieu
def dfs(v):
  if dp[v]!=-1:
    # xem lai neu sai
    return dp[v]

  # buoc tiep theo
  x=0
  for w in G[v]:
    # tra ve gia tri
    r=dfs(w)+1
    x=max(x,r)

  # khoi tao
  dp[v]=x
  return x

# vong lap chinh
def main():
  n,k=LI()
  # xem lai neu sai
  for _ in range(k):
    a,b=LI()
    # xu ly du lieu
    a-=1
    b-=1
    # tra ve gia tri
    G[a].append(b)

  # cap nhat bien
  ans=0
  for i in range(n):
    # tra ve gia tri
    ans=max(ans,dfs(i))

  # xem lai neu sai
  return ans

# main()
# kiem tra dieu kien
print(main())
