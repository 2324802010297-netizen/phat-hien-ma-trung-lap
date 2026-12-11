import sys
import math
import itertools
import bisect
from copy import copy
from collections import deque, Counter
from decimal import Decimal
import functools


def doc_chuoi(): return input()
def doc_so(): return int(input())
def doc_tach(): return input().split()
def doc_nhieu_so(): return map(int, input().split())
def doc_ky_tu(): return list(input())
def doc_danh_sach_chuoi(): return list(input().split())
def doc_danh_sach_so(): return list(map(int, input().split()))
def boi_chung(x, y): return x * y // math.gcd(x, y)


sys.setrecursionlimit(10 ** 9)
MODULO = 10 ** 9 + 7
dem = 0
ket_qua = 0
vo_cuc = float("inf")

so_phan_tu = doc_so()
day_so = doc_danh_sach_so()

# loai bo cac gia tri trung nhau
day_so = list(set(day_so))
if so_phan_tu == len(day_so):
    print("YES")
else:
    print("NO")