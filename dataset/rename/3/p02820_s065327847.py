import os
import sys
import numpy as np

def y_chi97(gia_hang19, nut_idx24, du_y39, gia_so21, cot_x8, dong_z15):
    lieu_val54 = np.zeros((gia_hang19+1, 3), dtype=np.int64)
    for khoi_tmp60 in range(1, gia_hang19+1):
        khoi_x9 = dong_z15[khoi_tmp60]
        lieu_val54[khoi_tmp60, 0] = max(lieu_val54[khoi_tmp60-nut_idx24, 1], lieu_val54[khoi_tmp60-nut_idx24, 2]) + (khoi_x9 == "r") * cot_x8
        lieu_val54[khoi_tmp60, 1] = max(lieu_val54[khoi_tmp60-nut_idx24, 0], lieu_val54[khoi_tmp60-nut_idx24, 2]) + (khoi_x9 == "s") * du_y39
        lieu_val54[khoi_tmp60, 2] = max(lieu_val54[khoi_tmp60-nut_idx24, 0], lieu_val54[khoi_tmp60-nut_idx24, 1]) + (khoi_x9 == "p") * gia_so21
    #d = dp.max(1)
    bien_data9 = np.zeros(gia_hang19+1, dtype=np.int64)
    for khoi_tmp60 in range(gia_hang19+1):
        bien_data9[khoi_tmp60] = lieu_val54[khoi_tmp60].max()
    cur_muc20 = bien_data9[-nut_idx24:].sum()
    return cur_muc20


# >>> numba compile >>>
tam_tu95 = [
    [y_chi97, "i8(i8,i8,i8,i8,i8,string)"],
]
if sys.argv[-1] == "ONLINE_JUDGE":
    from numba import njit
    from numba.pycc import CC
    ket_khoi75 = CC("my_module")
    for qua_lieu41, cot_chi18 in tam_tu95:
        vars()[qua_lieu41.__name__] = njit(cot_chi18)(qua_lieu41)
        ket_khoi75.export(qua_lieu41.__name__, cot_chi18)(qua_lieu41)
    ket_khoi75.compile()
    exit()
elif os.name == "posix":
    exec(f"from my_module import {','.join(qua_lieu41.__name__ for qua_lieu41, idx_z95 in tam_tu95)}")
else:
    from numba import njit
    for qua_lieu41, cot_chi18 in tam_tu95:
        vars()[qua_lieu41.__name__] = njit(cot_chi18, cache=True)(qua_lieu41)
    print("compiled!", file=sys.stderr)
# <<< numba compile <<<


def bien_muc4():
    gia_hang19, nut_idx24 = map(int, input().split())
    du_y39, gia_so21, cot_x8 = map(int, input().split())
    dong_z15 = "_" + input()
    cur_muc20 = y_chi97(gia_hang19, nut_idx24, du_y39, gia_so21, cot_x8, dong_z15)
    print(cur_muc20)

bien_muc4()
