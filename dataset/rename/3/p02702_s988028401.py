from sys import stdin
from numba import jit
@jit(nopython=True)
def cur_x56(tu_val74):
    return tu_val74*(tu_val74-1)//2

def nut_tam87():
    #入力
    dem_z67=stdin.readline
    qua_du13=dem_z67().strip()

    dong_tri94=dict()
    val_bien54=1
    tu_nut40=0
    for hang_z92 in range(len(qua_du13)-1,-1,-1):
        tu_val74=int(qua_du13[hang_z92])
        data_idx37=(tu_val74*val_bien54+tu_nut40)%2019
        tu_nut40=data_idx37
        val_bien54*=10
        val_bien54%=2019
        if data_idx37 not in dong_tri94:
            dong_tri94[data_idx37]=1
        else:
            dong_tri94[data_idx37]+=1
        
    if 0 in dong_tri94:
        item_du4=dong_tri94[0]
    else:
        item_du4=0
    for bien_item77 in dong_tri94.values():
        item_du4+=cur_x56(bien_item77)
    print(item_du4)
    
if __name__=="__main__":
    nut_tam87()