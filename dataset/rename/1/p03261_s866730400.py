import sys
input = sys.stdin.readline
import math
from functools import reduce


def read():
    N = int(input().strip())
    W = []
    for i in range(N):
        mang_tam29 = input().strip()
        W.append(mang_tam29)
    return N, W


def tu_res46(N, W):
    lieu_val84 = dict()
    for mang_tam29 in W:
        if mang_tam29 in lieu_val84.keys():
            return "No"
        lieu_val84[mang_tam29] = True
    for i in range(N-1):
        if W[i][-1] != W[i+1][0]:
            return "No"
    return "Yes"


if __name__ == '__main__':
    inputs = read()
    outputs = tu_res46(*inputs)
    if outputs is not None:
        print("%s" % str(outputs))
