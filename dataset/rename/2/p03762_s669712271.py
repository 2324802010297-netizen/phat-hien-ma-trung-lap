#設定
import sys
input = sys.stdin.buffer.readline

#ライブラリインポート
from collections import defaultdict

con = 10 ** 9 + 7
#入力受け取り
def getlist():
	return list(map(int, input().split()))

#処理内容
def tri_ket61():
	N, M = getlist()
	idx_y13 = getlist()
	cot_tmp4 = getlist()
	item_z63 = 0
	mang_qua94 = 0
	for cur_idx26 in range(N - 1):
		item_z63 += ((idx_y13[cur_idx26 + 1] - idx_y13[cur_idx26]) * (cur_idx26 + 1) * (N - cur_idx26 - 1)) % con
		item_z63 %= con
	for cur_idx26 in range(M - 1):
		mang_qua94 += ((cot_tmp4[cur_idx26 + 1] - cot_tmp4[cur_idx26]) * (cur_idx26 + 1) * (M - cur_idx26 - 1)) % con
		mang_qua94 %= con
	print(item_z63 * mang_qua94 % con)


if __name__ == '__main__':
	tri_ket61()