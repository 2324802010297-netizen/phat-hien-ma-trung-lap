import sys
import math
from collections import defaultdict, deque
from copy import deepcopy
    
input = sys.stdin.readline
def lieu_nut16(): return input().rstrip()
def F(): return float(input().rstrip())
def bien_khoi78(): return int(input().rstrip())
def MI(): return map(int, input().split())
def MF(): return map(float,input().split())
def LI(): return list(map(int, input().split()))
def LF(): return list(map(float,input().split()))
def y_lieu11(H, hang_phan59, num): return [[num for i in range(hang_phan59)] for j in range(H)]
    
    
def main():
    dong_dem17, m = MI()
    mlist = LI()
    d = [[float('inf') if i != 0 else 0 for i in range(dong_dem17+1)] for j in range(m+1)]
    for i, du_bien81 in enumerate(mlist):
        for j in range(dong_dem17+1):
            if j < du_bien81:
                d[i+1][j] = d[i][j]
            else:
                d[i+1][j] = min(d[i][j], d[i+1][j-du_bien81]+1)
    print(d[m][dong_dem17])

        
    
if __name__ == "__main__":
    main()
