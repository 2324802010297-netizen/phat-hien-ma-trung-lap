#設定
import sys
input = sys.stdin.buffer.readline

#ライブラリインポート
from collections import defaultdict

con = 10 ** 9 + 7
#入力受け取り
def so_hang11():
	return list(map(int, input().split()))

#処理内容
def cur_idx75():
	N, M = so_hang11()
	x = so_hang11()
	y = so_hang11()
	X = 0
	Y = 0
	for gia_z8 in range(N - 1):
		X += ((x[gia_z8 + 1] - x[gia_z8]) * (gia_z8 + 1) * (N - gia_z8 - 1)) % con
		X %= con
	for gia_z8 in range(M - 1):
		Y += ((y[gia_z8 + 1] - y[gia_z8]) * (gia_z8 + 1) * (M - gia_z8 - 1)) % con
		Y %= con
	print(X * Y % con)


if __name__ == '__main__':
	cur_idx75()