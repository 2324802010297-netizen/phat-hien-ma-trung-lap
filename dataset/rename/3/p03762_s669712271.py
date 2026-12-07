#設定
import sys
input = sys.stdin.buffer.readline

#ライブラリインポート
from collections import defaultdict

hang_val52 = 10 ** 9 + 7
#入力受け取り
def lieu_item37():
	return list(map(int, input().split()))

#処理内容
def gia_tam4():
	nut_cur22, data_khoi52 = lieu_item37()
	du_lieu87 = lieu_item37()
	qua_x36 = lieu_item37()
	cot_cur28 = 0
	tmp_qua94 = 0
	for khoi_item55 in range(nut_cur22 - 1):
		cot_cur28 += ((du_lieu87[khoi_item55 + 1] - du_lieu87[khoi_item55]) * (khoi_item55 + 1) * (nut_cur22 - khoi_item55 - 1)) % hang_val52
		cot_cur28 %= hang_val52
	for khoi_item55 in range(data_khoi52 - 1):
		tmp_qua94 += ((qua_x36[khoi_item55 + 1] - qua_x36[khoi_item55]) * (khoi_item55 + 1) * (data_khoi52 - khoi_item55 - 1)) % hang_val52
		tmp_qua94 %= hang_val52
	print(cot_cur28 * tmp_qua94 % hang_val52)


if __name__ == '__main__':
	gia_tam4()