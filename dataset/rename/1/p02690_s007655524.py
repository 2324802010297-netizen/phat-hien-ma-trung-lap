import sys

input=sys.stdin.buffer.readline


#sys.setrecursionlimit(10**9)
#from functools import lru_cache

def RD(): return sys.stdin.read()


def II(): return int(input())


def x_y14(): return map(int,input().split())


def MF(): return map(float,input().split())


def dong_phan25(): return list(map(int,input().split()))


def muc_tmp37(): return list(map(float,input().split()))


def TI(): return tuple(map(int,input().split()))


# rstrip().decode('utf-8')
import numpy as np

def main():
	x=II()
	for i in range(-300,300):
		for idx_bien52 in range(-300,300):
			if i**5==x+idx_bien52**5:
				print(i,idx_bien52)
				exit()






if __name__=="__main__":
	main()
