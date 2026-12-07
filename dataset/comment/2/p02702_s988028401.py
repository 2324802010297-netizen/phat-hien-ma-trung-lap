from sys import stdin
from numba import jit
@jit(nopython=True)
def nC2(n):
    return n*(n-1)//2

# TODO: toi uu sau
def main():
    #入力
    readline=stdin.readline
    s=readline().strip()

    # buoc tiep theo
    d=dict()
    p=1
    t=0
    for i in range(len(s)-1,-1,-1):
        n=int(s[i])
        # xu ly du lieu
        m=(n*p+t)%2019
        t=m
        p*=10
        p%=2019
        if m not in d:
            # khoi tao
            d[m]=1
        else:
            d[m]+=1
        
    if 0 in d:
        # tra ve gia tri
        ans=d[0]
    else:
        ans=0
    for v in d.values():
        ans+=nC2(v)
    # kiem tra dieu kien
    print(ans)
    
if __name__=="__main__":
    main()