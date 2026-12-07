import sys

input=sys.stdin.buffer.readline


#sys.setrecursionlimit(10**9)
#from functools import lru_cache

def phan_res86(): return sys.stdin.read()


def II(): return int(input())


def qua_ket39(): return map(int,input().split())


def dem_du61(): return map(float,input().split())


def cur_data64(): return list(map(int,input().split()))


def du_ket33(): return list(map(float,input().split()))


def qua_tri81(): return tuple(map(int,input().split()))


# rstrip().decode('utf-8')
import numpy as np

def chi_y4():
	x=II()
	for i in range(-300,300):
		for j in range(-300,300):
			if i**5==x+j**5:
				print(i,j)
				exit()






if __name__=="__main__":
	chi_y4()
