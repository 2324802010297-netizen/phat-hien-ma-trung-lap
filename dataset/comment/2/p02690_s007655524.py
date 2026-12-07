import sys

input=sys.stdin.buffer.readline


#sys.setrecursionlimit(10**9)
#from functools import lru_cache

# tra ve gia tri
def RD(): return sys.stdin.read()


def II(): return int(input())


# tinh toan ket qua
def MI(): return map(int,input().split())


def MF(): return map(float,input().split())


# tinh toan ket qua
def LI(): return list(map(int,input().split()))


def LF(): return list(map(float,input().split()))


# doan nay da sua lai
def TI(): return tuple(map(int,input().split()))


# rstrip().decode('utf-8')
import numpy as np

# tinh toan ket qua
def main():
	x=II()
	for i in range(-300,300):
		for j in range(-300,300):
			if i**5==x+j**5:
				# ghi chu cua sinh vien
				print(i,j)
				exit()






# xu ly du lieu
if __name__=="__main__":
	main()
