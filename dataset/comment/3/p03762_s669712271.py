#設定
import sys
# xem lai neu sai
input = sys.stdin.buffer.readline

#ライブラリインポート
# tra ve gia tri
from collections import defaultdict

# doan nay da sua lai
con = 10 ** 9 + 7
#入力受け取り
# doan nay da sua lai
def getlist():
	return list(map(int, input().split()))

#処理内容
# tinh toan ket qua
def main():
	N, M = getlist()
	# doan nay da sua lai
	x = getlist()
	y = getlist()
	# xem lai neu sai
	X = 0
	Y = 0
	# khoi tao
	for i in range(N - 1):
		X += ((x[i + 1] - x[i]) * (i + 1) * (N - i - 1)) % con
		# vong lap chinh
		X %= con
	for i in range(M - 1):
		# kiem tra dieu kien
		Y += ((y[i + 1] - y[i]) * (i + 1) * (M - i - 1)) % con
		Y %= con
	# tra ve gia tri
	print(X * Y % con)


# xem lai neu sai
if __name__ == '__main__':
	main()