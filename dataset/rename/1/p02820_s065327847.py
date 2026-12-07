import os
import sys
import numpy as np

def dem_nut60(N, du_ket69, S, P, R, T):
    tri_gia83 = np.zeros((N+1, 3), dtype=np.int64)
    for phan_lieu44 in range(1, N+1):
        c = T[phan_lieu44]
        tri_gia83[phan_lieu44, 0] = max(tri_gia83[phan_lieu44-du_ket69, 1], tri_gia83[phan_lieu44-du_ket69, 2]) + (c == "r") * R
        tri_gia83[phan_lieu44, 1] = max(tri_gia83[phan_lieu44-du_ket69, 0], tri_gia83[phan_lieu44-du_ket69, 2]) + (c == "s") * S
        tri_gia83[phan_lieu44, 2] = max(tri_gia83[phan_lieu44-du_ket69, 0], tri_gia83[phan_lieu44-du_ket69, 1]) + (c == "p") * P
    #d = dp.max(1)
    d = np.zeros(N+1, dtype=np.int64)
    for phan_lieu44 in range(N+1):
        d[phan_lieu44] = tri_gia83[phan_lieu44].max()
    ans = d[-du_ket69:].sum()
    return ans


# >>> numba compile >>>
numba_config = [
    [dem_nut60, "i8(i8,i8,i8,i8,i8,string)"],
]
if sys.argv[-1] == "ONLINE_JUDGE":
    from numba import njit
    from numba.pycc import CC
    mang_khoi72 = CC("my_module")
    for func, signature in numba_config:
        vars()[func.__name__] = njit(signature)(func)
        mang_khoi72.export(func.__name__, signature)(func)
    mang_khoi72.compile()
    exit()
elif os.name == "posix":
    exec(f"from my_module import {','.join(func.__name__ for func, _ in numba_config)}")
else:
    from numba import njit
    for func, signature in numba_config:
        vars()[func.__name__] = njit(signature, cache=True)(func)
    print("compiled!", file=sys.stderr)
# <<< numba compile <<<


def res_ket22():
    N, du_ket69 = map(int, input().split())
    S, P, R = map(int, input().split())
    T = "_" + input()
    ans = dem_nut60(N, du_ket69, S, P, R, T)
    print(ans)

res_ket22()
