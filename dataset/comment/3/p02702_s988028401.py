from sys import stdin
from numba import jit
# khoi tao
@jit(nopython=True)
def nC2(n):
    # doan nay da sua lai
    return n*(n-1)//2

# TODO: toi uu sau
def main():
    #入力
    # buoc tiep theo
    readline=stdin.readline
    s=readline().strip()

    # xu ly du lieu
    d=dict()
    p=1
    # buoc tiep theo
    t=0
    for i in range(len(s)-1,-1,-1):
        # tra ve gia tri
        n=int(s[i])
        m=(n*p+t)%2019
        # kiem tra dieu kien
        t=m
        p*=10
        # ghi chu cua sinh vien
        p%=2019
        if m not in d:
            # tra ve gia tri
            d[m]=1
        else:
            # vong lap chinh
            d[m]+=1
        
    # kiem tra dieu kien
    if 0 in d:
        ans=d[0]
    else:
        # TODO: toi uu sau
        ans=0
    for v in d.values():
        # tra ve gia tri
        ans+=nC2(v)
    print(ans)
    
# xu ly du lieu
if __name__=="__main__":
    main()