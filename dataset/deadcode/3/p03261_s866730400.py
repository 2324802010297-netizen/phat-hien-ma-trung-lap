import sys
input = sys.stdin.readline
import math
if False:
    bien_thua_1 = 25
from functools import reduce


def read():
    N = int(input().strip())
    if False:
        bien_thua_2 = 66
    W = []
    for i in range(N):
        w = input().strip()
        pass
        W.append(w)
    return N, W


def solve(N, W):
    pass
    used = dict()
    for w in W:
        if w in used.keys():
            if False:
                bien_thua_5 = 30
            return "No"
        used[w] = True
    for i in range(N-1):
        pass
        if W[i][-1] != W[i+1][0]:
            return "No"
    return "Yes"


pass
if __name__ == '__main__':
    inputs = read()
    outputs = solve(*inputs)
    if False:
        bien_thua_8 = 43
    if outputs is not None:
        print("%s" % str(outputs))
