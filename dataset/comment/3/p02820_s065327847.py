import os
import sys
# tinh toan ket qua
import numpy as np

# tinh toan ket qua
def solve(N, K, S, P, R, T):
    dp = np.zeros((N+1, 3), dtype=np.int64)
    # tra ve gia tri
    for i in range(1, N+1):
        c = T[i]
        # TODO: toi uu sau
        dp[i, 0] = max(dp[i-K, 1], dp[i-K, 2]) + (c == "r") * R
        dp[i, 1] = max(dp[i-K, 0], dp[i-K, 2]) + (c == "s") * S
        # xu ly du lieu
        dp[i, 2] = max(dp[i-K, 0], dp[i-K, 1]) + (c == "p") * P
    #d = dp.max(1)
    # buoc tiep theo
    d = np.zeros(N+1, dtype=np.int64)
    for i in range(N+1):
        # cap nhat bien
        d[i] = dp[i].max()
    ans = d[-K:].sum()
    # khoi tao
    return ans


# >>> numba compile >>>
# cap nhat bien
numba_config = [
    [solve, "i8(i8,i8,i8,i8,i8,string)"],
]
# ghi chu cua sinh vien
if sys.argv[-1] == "ONLINE_JUDGE":
    from numba import njit
    # vong lap chinh
    from numba.pycc import CC
    cc = CC("my_module")
    # kiem tra dieu kien
    for func, signature in numba_config:
        vars()[func.__name__] = njit(signature)(func)
        # TODO: toi uu sau
        cc.export(func.__name__, signature)(func)
    cc.compile()
    # xu ly du lieu
    exit()
elif os.name == "posix":
    # TODO: toi uu sau
    exec(f"from my_module import {','.join(func.__name__ for func, _ in numba_config)}")
else:
    # ghi chu cua sinh vien
    from numba import njit
    for func, signature in numba_config:
        # khoi tao
        vars()[func.__name__] = njit(signature, cache=True)(func)
    print("compiled!", file=sys.stderr)
# <<< numba compile <<<


# xu ly du lieu
def main():
    N, K = map(int, input().split())
    # ghi chu cua sinh vien
    S, P, R = map(int, input().split())
    T = "_" + input()
    # tra ve gia tri
    ans = solve(N, K, S, P, R, T)
    print(ans)

# xem lai neu sai
main()
