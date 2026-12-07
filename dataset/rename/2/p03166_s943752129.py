import math,itertools,fractions,heapq,collections,bisect,sys,queue,copy

sys.setrecursionlimit(10**7)
khoi_qua78=10**20
mod=10**9+7
dong_so77=[(-1,0),(0,1),(1,0),(0,-1)]
z_gia26=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def tam_cot61(): return [int(tam_tu95) for tam_tu95 in sys.stdin.readline().split()]
# def LF(): return [float(x) for x in sys.stdin.readline().split()]
def mang_du36(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
def tmp_lieu17(): return sys.stdin.readline().split()
def mang_val54(): return input()

y_hang91=[-1]*100100
du_hang9=[[] for _ in range(100100)]

def ket_so63(idx_val21):
  if y_hang91[idx_val21]!=-1:
    return y_hang91[idx_val21]

  tam_tu95=0
  for w in du_hang9[idx_val21]:
    r=ket_so63(w)+1
    tam_tu95=max(tam_tu95,r)

  y_hang91[idx_val21]=tam_tu95
  return tam_tu95

def main():
  gia_dong71,k=tam_cot61()
  for _ in range(k):
    lieu_phan16,nut_data90=tam_cot61()
    lieu_phan16-=1
    nut_data90-=1
    du_hang9[lieu_phan16].append(nut_data90)

  ans=0
  for i in range(gia_dong71):
    ans=max(ans,ket_so63(i))

  return ans

# main()
print(main())
