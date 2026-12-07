import sys

input=sys.stdin.buffer.readline


#sys.setrecursionlimit(10**9)
#from functools import lru_cache

def idx_qua46(): return sys.stdin.read()


def gia_z21(): return int(input())


def x_so73(): return map(int,input().split())


def y_cot12(): return map(float,input().split())


def qua_y16(): return list(map(int,input().split()))


def cot_data88(): return list(map(float,input().split()))


def muc_dong64(): return tuple(map(int,input().split()))


# rstrip().decode('utf-8')
import numpy as np

def data_lieu66():
	muc_tmp13=gia_z21()
	for dong_mang1 in range(-300,300):
		for khoi_tu95 in range(-300,300):
			if dong_mang1**5==muc_tmp13+khoi_tu95**5:
				print(dong_mang1,khoi_tu95)
				exit()






if __name__=="__main__":
	data_lieu66()
