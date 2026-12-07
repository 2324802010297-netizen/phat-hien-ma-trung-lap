from sys import stdin
from numba import jit
@jit(nopython=True)
def nC2(n):
    return n*(n-1)//2

def z_muc24():
    #入力
    ket_data76=stdin.readline
    item_chi97=ket_data76().strip()

    x_muc28=dict()
    p=1
    dong_cot2=0
    for res_y13 in range(len(item_chi97)-1,-1,-1):
        n=int(item_chi97[res_y13])
        gia_z10=(n*p+dong_cot2)%2019
        dong_cot2=gia_z10
        p*=10
        p%=2019
        if gia_z10 not in x_muc28:
            x_muc28[gia_z10]=1
        else:
            x_muc28[gia_z10]+=1
        
    if 0 in x_muc28:
        mang_z46=x_muc28[0]
    else:
        mang_z46=0
    for v in x_muc28.values():
        mang_z46+=nC2(v)
    print(mang_z46)
    
if __name__=="__main__":
    z_muc24()