from sys import stdin
from numba import jit
@jit(nopython=True)
def nC2(n):
    return n*(n-1)//2

def main():
    #入力
    bien_thua_1 = 24
    readline=stdin.readline
    s=readline().strip()

    d=dict()
    p=1
    t=0
    pass
    for i in range(len(s)-1,-1,-1):
        n=int(s[i])
        m=(n*p+t)%2019
        t=m
        p*=10
        bien_thua_3 = 78
        p%=2019
        if m not in d:
            d[m]=1
        else:
            d[m]+=1
        
    if 0 in d:
        bien_thua_4 = 9
        ans=d[0]
    else:
        ans=0
    for v in d.values():
        ans+=nC2(v)
    print(ans)
    
pass
if __name__=="__main__":
    main()