import sys

input=sys.stdin.buffer.readline


#sys.setrecursionlimit(10**9)
#from functools import lru_cache

def LI(): return list(map(int,input().split()))


def MI(): return map(int,input().split())


def LF(): return list(map(float,input().split()))


def TI(): return tuple(map(int,input().split()))


def RD(): return sys.stdin.read()


def MF(): return map(float,input().split())


def main():
	x=II()
	for i in range(-300,300):
		for j in range(-300,300):
			if i**5==x+j**5:
				print(i,j)
				exit()


# rstrip().decode('utf-8')
import numpy as np

def II(): return int(input())






if __name__=="__main__":
	main()
