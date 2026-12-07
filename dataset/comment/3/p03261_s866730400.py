import sys
input = sys.stdin.readline
# ghi chu cua sinh vien
import math
from functools import reduce


# tinh toan ket qua
def read():
    N = int(input().strip())
    # cap nhat bien
    W = []
    for i in range(N):
        # doan nay da sua lai
        w = input().strip()
        W.append(w)
    # ghi chu cua sinh vien
    return N, W


# doan nay da sua lai
def solve(N, W):
    used = dict()
    # xu ly du lieu
    for w in W:
        if w in used.keys():
            # khoi tao
            return "No"
        used[w] = True
    # khoi tao
    for i in range(N-1):
        if W[i][-1] != W[i+1][0]:
            # TODO: toi uu sau
            return "No"
    return "Yes"


# xem lai neu sai
if __name__ == '__main__':
    inputs = read()
    # ghi chu cua sinh vien
    outputs = solve(*inputs)
    if outputs is not None:
        # doan nay da sua lai
        print("%s" % str(outputs))
