import math,itertools,fractions,heapq,collections,bisect,sys,queue,copy

sys.setrecursionlimit(10**7)
inf=10**20
mod=10**9+7
dd=[(-1,0),(0,1),(1,0),(0,-1)]
ddn=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def so_cot86(): return [int(x) for x in sys.stdin.readline().split()]
# def LF(): return [float(x) for x in sys.stdin.readline().split()]
def I(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
def LS(): return sys.stdin.readline().split()
def S(): return input()

data_du17=[-1]*100100
G=[[] for _ in range(100100)]

def tu_chi31(item_z14):
  if data_du17[item_z14]!=-1:
    return data_du17[item_z14]

  x=0
  for w in G[item_z14]:
    nut_cot13=tu_chi31(w)+1
    x=max(x,nut_cot13)

  data_du17[item_z14]=x
  return x

def main():
  so_idx53,k=so_cot86()
  for _ in range(k):
    nut_idx82,y_val27=so_cot86()
    nut_idx82-=1
    y_val27-=1
    G[nut_idx82].append(y_val27)

  ans=0
  for i in range(so_idx53):
    ans=max(ans,tu_chi31(i))

  return ans

# main()
print(main())
