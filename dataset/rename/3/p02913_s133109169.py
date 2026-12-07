from collections import defaultdict

class khoi_dem44(object):
    def __init__(self, nut_du74: str, so_chi63: int = 10 ** 9 + 7, x_item29: int = 10 ** 5 + 7):
        self.S = nut_du74
        self.N = nut_ket15 = len(nut_du74)
        self.MOD = so_chi63
        self.BASE = x_item29
        self.S_arr = [ord(so_tam37) for so_tam37 in nut_du74]

        self.POWER = [1] * (nut_ket15 + 1)
        self.HASH  = [0] * (nut_ket15 + 1)
        cot_cur98, khoi_dong15 = 1, 0
        for tmp_tam14 in range(nut_ket15):
            self.POWER[tmp_tam14 + 1] = cot_cur98 = (cot_cur98 * x_item29) % so_chi63
            self.HASH[tmp_tam14 + 1] = khoi_dong15 = (khoi_dong15 * x_item29 + self.S_arr[tmp_tam14]) % so_chi63

    def hash(self, qua_dem39: int, tu_bien20: int):
        # get hash for S[l:r]
        so_hang73 = self.HASH[tu_bien20] - (self.HASH[qua_dem39] * self.POWER[tu_bien20 - qua_dem39] % self.MOD)
        if so_hang73 < 0:
            so_hang73 += self.MOD
        return so_hang73

# 汎用的な二分探索のテンプレ
# check_func(x) = true となるxの最小値を探索する
# left : check_func(x) = falseとなるx
# right: check_func(x) = true となるx
# search_max: check_func(x) = true となるxの"最大値"を探索する場合はTrue
# check_func: answer <= x であればcheck_func(x) = true となるような関数
def khoi_cot65(tri_val94: int, ket_z72: int, chi_bien41, du_tmp42:bool=False):
    # ok と ng のどちらが大きいかわからないことを考慮
    while abs(ket_z72 - tri_val94) > 1:
        mang_dem85 = (tri_val94 + ket_z72) // 2
    
        if chi_bien41(mang_dem85) ^ du_tmp42:
            ket_z72 = mang_dem85
            # print(left, right, mid, 't')
        else:
            tri_val94 = mang_dem85
            # print(left, right, mid, 'f')

    return tri_val94 if du_tmp42 else ket_z72

def phan_chi67():
    nut_ket15 = int(input())
    nut_du74 = input()

    muc_tu59 = khoi_dem44(nut_du74, MOD=998244353, BASE=37)

    # 長さLの部分文字列同士が、範囲を重ねず同じ文字列となる場合はTrue,
    # そうでない場合はFalseを返す関数
    def cot_qua32(x_khoi5):
        if x_khoi5 == 0:
            return True
        mang_dem64 = defaultdict(list)
        for tmp_tam14 in range(nut_ket15 - x_khoi5 + 1):
            so_hang73 = muc_tu59.hash(tmp_tam14, tmp_tam14 + x_khoi5)
            # hashが衝突しても文字列が完全に一致するか分からないので、
            # 衝突した場合は文字列が完全に一致するか調べ、かつ
            # 文字列同士がSの中で重なるような範囲にない場合はOKとする
            for so_cur79 in mang_dem64[so_hang73]:
                if so_cur79+x_khoi5 <= tmp_tam14 and nut_du74[tmp_tam14:tmp_tam14+x_khoi5] == nut_du74[so_cur79:so_cur79+x_khoi5]:
                    return True
            mang_dem64[so_hang73].append(tmp_tam14)

        return False
    # 範囲が重ならないことが条件にあるので、答えは最大でもN // 2（文字列の長さの半分）となる。
    # ただし、二分探索する上で絶対に答えとならない範囲を含めたいので、
    # 探索範囲としてはN // 2 + 1 と、+1しておく。
    cur_tri89 = khoi_cot65(0, nut_ket15 // 2 + 1, cot_qua32, search_max=True)
    print(cur_tri89)

if __name__ == '__main__':
    phan_chi67()