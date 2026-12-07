import os
import sys
import numpy as np

def dem_nut23(cur_bien61, idx_bien29, z_tmp6, P, lieu_muc82, T):
    cot_phan19 = np.zeros((cur_bien61+1, 3), dtype=np.int64)
    for i in range(1, cur_bien61+1):
        c = T[i]
        cot_phan19[i, 0] = max(cot_phan19[i-idx_bien29, 1], cot_phan19[i-idx_bien29, 2]) + (c == "r") * lieu_muc82
        cot_phan19[i, 1] = max(cot_phan19[i-idx_bien29, 0], cot_phan19[i-idx_bien29, 2]) + (c == "s") * z_tmp6
        cot_phan19[i, 2] = max(cot_phan19[i-idx_bien29, 0], cot_phan19[i-idx_bien29, 1]) + (c == "p") * P
    #d = dp.max(1)
    d = np.zeros(cur_bien61+1, dtype=np.int64)
    for i in range(cur_bien61+1):
        d[i] = cot_phan19[i].max()
    tri_du10 = d[-idx_bien29:].sum()
    return tri_du10


# >>> numba compile >>>
du_item68 = [
    [dem_nut23, "i8(i8,i8,i8,i8,i8,string)"],
]
if sys.argv[-1] == "ONLINE_JUDGE":
    from numba import njit
    from numba.pycc import CC
    cc = CC("my_module")
    for ket_data10, x_khoi90 in du_item68:
        vars()[ket_data10.__name__] = njit(x_khoi90)(ket_data10)
        cc.export(ket_data10.__name__, x_khoi90)(ket_data10)
    cc.compile()
    exit()
elif os.name == "posix":
    exec(f"from my_module import {','.join(ket_data10.__name__ for ket_data10, _ in du_item68)}")
else:
    from numba import njit
    for ket_data10, x_khoi90 in du_item68:
        vars()[ket_data10.__name__] = njit(x_khoi90, cache=True)(ket_data10)
    print("compiled!", file=sys.stderr)
# <<< numba compile <<<


def phan_ket9():
    cur_bien61, idx_bien29 = map(int, input().split())
    z_tmp6, P, lieu_muc82 = map(int, input().split())
    T = "_" + input()
    tri_du10 = dem_nut23(cur_bien61, idx_bien29, z_tmp6, P, lieu_muc82, T)
    print(tri_du10)

phan_ket9()
