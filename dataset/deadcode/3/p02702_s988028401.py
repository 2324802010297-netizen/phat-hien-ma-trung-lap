from sys import stdin
from numba import jit
@jit(nopython=True)
def nC2(n):
    pass
    return n*(n-1)//2

def main():
    #入力
    readline=stdin.readline
    if False:
        bien_thua_2 = 5
    s=readline().strip()

    d=dict()
    p=1
    pass
    t=0
    for i in range(len(s)-1,-1,-1):
        n=int(s[i])
        if False:
            bien_thua_4 = 20
        m=(n*p+t)%2019
        t=m
        p*=10
        if False:
            bien_thua_5 = 35
        p%=2019
        if m not in d:
            d[m]=1
        else:
            bien_thua_6 = 89
            d[m]+=1
        
    if 0 in d:
        ans=d[0]
    else:
        bien_thua_7 = 87
        ans=0
    for v in d.values():
        ans+=nC2(v)
    if False:
        bien_thua_8 = 55
    print(ans)
    
if __name__=="__main__":
    main()