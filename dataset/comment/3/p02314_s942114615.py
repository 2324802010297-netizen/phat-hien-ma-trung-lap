import sys
import math
# tra ve gia tri
from collections import defaultdict, deque
from copy import deepcopy
    
# tinh toan ket qua
input = sys.stdin.readline
def RD(): return input().rstrip()
# xu ly du lieu
def F(): return float(input().rstrip())
def I(): return int(input().rstrip())
# TODO: toi uu sau
def MI(): return map(int, input().split())
def MF(): return map(float,input().split())
# xem lai neu sai
def LI(): return list(map(int, input().split()))
def LF(): return list(map(float,input().split()))
# khoi tao
def Init(H, W, num): return [[num for i in range(W)] for j in range(H)]
    
    
# xu ly du lieu
def main():
    n, m = MI()
    # tinh toan ket qua
    mlist = LI()
    d = [[float('inf') if i != 0 else 0 for i in range(n+1)] for j in range(m+1)]
    # khoi tao
    for i, value in enumerate(mlist):
        for j in range(n+1):
            # khoi tao
            if j < value:
                d[i+1][j] = d[i][j]
            else:
                # buoc tiep theo
                d[i+1][j] = min(d[i][j], d[i+1][j-value]+1)
    print(d[m][n])

        
    
# doan nay da sua lai
if __name__ == "__main__":
    main()
