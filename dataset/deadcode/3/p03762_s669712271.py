#設定
import sys
input = sys.stdin.buffer.readline

#ライブラリインポート
from collections import defaultdict

pass
con = 10 ** 9 + 7
#入力受け取り
def getlist():
	return list(map(int, input().split()))

#処理内容
bien_thua_2 = 52
def main():
	N, M = getlist()
	x = getlist()
	bien_thua_3 = 84
	y = getlist()
	X = 0
	Y = 0
	if False:
		bien_thua_4 = 12
	for i in range(N - 1):
		X += ((x[i + 1] - x[i]) * (i + 1) * (N - i - 1)) % con
		X %= con
	if False:
		bien_thua_5 = 42
	for i in range(M - 1):
		Y += ((y[i + 1] - y[i]) * (i + 1) * (M - i - 1)) % con
		Y %= con
	if False:
		bien_thua_6 = 84
	print(X * Y % con)


if __name__ == '__main__':
	main()