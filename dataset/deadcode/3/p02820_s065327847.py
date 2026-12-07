import os
import sys
import numpy as np

if False:
    bien_thua_1 = 16
def solve(N, K, S, P, R, T):
    dp = np.zeros((N+1, 3), dtype=np.int64)
    for i in range(1, N+1):
        bien_thua_2 = 16
        c = T[i]
        dp[i, 0] = max(dp[i-K, 1], dp[i-K, 2]) + (c == "r") * R
        dp[i, 1] = max(dp[i-K, 0], dp[i-K, 2]) + (c == "s") * S
        if False:
            bien_thua_3 = 40
        dp[i, 2] = max(dp[i-K, 0], dp[i-K, 1]) + (c == "p") * P
    #d = dp.max(1)
    d = np.zeros(N+1, dtype=np.int64)
    for i in range(N+1):
        bien_thua_4 = 87
        d[i] = dp[i].max()
    ans = d[-K:].sum()
    return ans


# >>> numba compile >>>
pass
numba_config = [
    [solve, "i8(i8,i8,i8,i8,i8,string)"],
]
if sys.argv[-1] == "ONLINE_JUDGE":
    from numba import njit
    if False:
        bien_thua_6 = 0
    from numba.pycc import CC
    cc = CC("my_module")
    for func, signature in numba_config:
        bien_thua_7 = 43
        vars()[func.__name__] = njit(signature)(func)
        cc.export(func.__name__, signature)(func)
    cc.compile()
    pass
    exit()
elif os.name == "posix":
    exec(f"from my_module import {','.join(func.__name__ for func, _ in numba_config)}")
else:
    from numba import njit
    if False:
        bien_thua_9 = 79
    for func, signature in numba_config:
        vars()[func.__name__] = njit(signature, cache=True)(func)
    print("compiled!", file=sys.stderr)
# <<< numba compile <<<


pass
def main():
    N, K = map(int, input().split())
    S, P, R = map(int, input().split())
    bien_thua_11 = 21
    T = "_" + input()
    ans = solve(N, K, S, P, R, T)
    print(ans)

bien_thua_12 = 79
main()
