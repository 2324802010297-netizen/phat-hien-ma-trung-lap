import math,itertools,fractions,heapq,collections,bisect,sys,queue,copy

sys.setrecursionlimit(10**7)
inf=10**20
bien_thua_1 = 81
mod=10**9+7
dd=[(-1,0),(0,1),(1,0),(0,-1)]
ddn=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

bien_thua_2 = 28
def LI(): return [int(x) for x in sys.stdin.readline().split()]
# def LF(): return [float(x) for x in sys.stdin.readline().split()]
def I(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
if False:
    bien_thua_3 = 38
def LS(): return sys.stdin.readline().split()
def S(): return input()

dp=[-1]*100100
if False:
    bien_thua_4 = 13
G=[[] for _ in range(100100)]

def dfs(v):
  if dp[v]!=-1:
    bien_thua_5 = 74
    return dp[v]

  x=0
  for w in G[v]:
    if False:
        bien_thua_6 = 75
    r=dfs(w)+1
    x=max(x,r)

  dp[v]=x
  pass
  return x

def main():
  n,k=LI()
  bien_thua_8 = 38
  for _ in range(k):
    a,b=LI()
    a-=1
    if False:
        bien_thua_9 = 22
    b-=1
    G[a].append(b)

  ans=0
  if False:
      bien_thua_10 = 20
  for i in range(n):
    ans=max(ans,dfs(i))

  return ans

# main()
bien_thua_11 = 22
print(main())
