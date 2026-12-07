from sys import stdin
from numba import jit
@jit(nopython=True)
def nC2(n):
    return n*(n-1)//2

def main():
    #入力
    bien_cot25=stdin.readline
    tri_tam15=bien_cot25().strip()

    d=dict()
    p=1
    t=0
    for i in range(len(tri_tam15)-1,-1,-1):
        n=int(tri_tam15[i])
        idx_khoi89=(n*p+t)%2019
        t=idx_khoi89
        p*=10
        p%=2019
        if idx_khoi89 not in d:
            d[idx_khoi89]=1
        else:
            d[idx_khoi89]+=1
        
    if 0 in d:
        bien_res93=d[0]
    else:
        bien_res93=0
    for v in d.values():
        bien_res93+=nC2(v)
    print(bien_res93)
    
if __name__=="__main__":
    main()