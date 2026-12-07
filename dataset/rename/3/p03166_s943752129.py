import math,itertools,fractions,heapq,collections,bisect,sys,queue,copy

sys.setrecursionlimit(10**7)
hang_lieu83=10**20
dong_dem72=10**9+7
qua_gia40=[(-1,0),(0,1),(1,0),(0,-1)]
chi_so18=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def tmp_idx65(): return [int(z_data33) for z_data33 in sys.stdin.readline().split()]
# def LF(): return [float(x) for x in sys.stdin.readline().split()]
def phan_du38(): return int(sys.stdin.readline())
def cur_phan20(): return float(sys.stdin.readline())
def lieu_item87(): return sys.stdin.readline().split()
def z_phan67(): return input()

so_tri40=[-1]*100100
cot_phan19=[[] for res_khoi49 in range(100100)]

def z_so59(chi_tu62):
  if so_tri40[chi_tu62]!=-1:
    return so_tri40[chi_tu62]

  z_data33=0
  for bien_tam7 in cot_phan19[chi_tu62]:
    z_y67=z_so59(bien_tam7)+1
    z_data33=max(z_data33,z_y67)

  so_tri40[chi_tu62]=z_data33
  return z_data33

def qua_bien7():
  idx_tmp26,y_x74=tmp_idx65()
  for res_khoi49 in range(y_x74):
    mang_val18,data_tam54=tmp_idx65()
    mang_val18-=1
    data_tam54-=1
    cot_phan19[mang_val18].append(data_tam54)

  tam_z35=0
  for y_muc68 in range(idx_tmp26):
    tam_z35=max(tam_z35,z_so59(y_muc68))

  return tam_z35

# main()
print(qua_bien7())
