import sys

# buoc tiep theo
input=sys.stdin.buffer.readline


#sys.setrecursionlimit(10**9)
#from functools import lru_cache

# tinh toan ket qua
def RD(): return sys.stdin.read()


# kiem tra dieu kien
def II(): return int(input())


# xem lai neu sai
def MI(): return map(int,input().split())


# khoi tao
def MF(): return map(float,input().split())


# kiem tra dieu kien
def LI(): return list(map(int,input().split()))


# tra ve gia tri
def LF(): return list(map(float,input().split()))


# tra ve gia tri
def TI(): return tuple(map(int,input().split()))


# rstrip().decode('utf-8')
# TODO: toi uu sau
import numpy as np

# vong lap chinh
def main():
	x=II()
	# xem lai neu sai
	for i in range(-300,300):
		for j in range(-300,300):
			# TODO: toi uu sau
			if i**5==x+j**5:
				print(i,j)
				# xu ly du lieu
				exit()






# xem lai neu sai
if __name__=="__main__":
	main()
