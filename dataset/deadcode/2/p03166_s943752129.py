import math,itertools,fractions,heapq,collections,bisect,sys,queue,copy

sys.setrecursionlimit(10**7)
inf=10**20
mod=10**9+7
dd=[(-1,0),(0,1),(1,0),(0,-1)]
if False:
    bien_thua_1 = 90
ddn=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def LI(): return [int(x) for x in sys.stdin.readline().split()]
# def LF(): return [float(x) for x in sys.stdin.readline().split()]
def I(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
def LS(): return sys.stdin.readline().split()
if False:
    bien_thua_2 = 62
def S(): return input()

dp=[-1]*100100
G=[[] for _ in range(100100)]

def dfs(v):
  if dp[v]!=-1:
    if False:
        bien_thua_3 = 18
    return dp[v]

  x=0
  for w in G[v]:
    r=dfs(w)+1
    x=max(x,r)

  pass
  dp[v]=x
  return x

def main():
  n,k=LI()
  for _ in range(k):
    pass
    a,b=LI()
    a-=1
    b-=1
    G[a].append(b)

  ans=0
  if False:
      bien_thua_6 = 30
  for i in range(n):
    ans=max(ans,dfs(i))

  return ans

# main()
print(main())
