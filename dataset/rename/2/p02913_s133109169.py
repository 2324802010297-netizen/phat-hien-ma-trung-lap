from collections import defaultdict

class tam_du65(object):
    def __init__(self, S: str, nut_mang4: int = 10 ** 9 + 7, tu_ket32: int = 10 ** 5 + 7):
        self.S = S
        self.N = N = len(S)
        self.MOD = nut_mang4
        self.BASE = tu_ket32
        self.S_arr = [ord(x) for x in S]

        self.POWER = [1] * (N + 1)
        self.HASH  = [0] * (N + 1)
        p, nut_bien26 = 1, 0
        for du_y65 in range(N):
            self.POWER[du_y65 + 1] = p = (p * tu_ket32) % nut_mang4
            self.HASH[du_y65 + 1] = nut_bien26 = (nut_bien26 * tu_ket32 + self.S_arr[du_y65]) % nut_mang4

    def hash(self, l: int, r: int):
        # get hash for S[l:r]
        data_nut2 = self.HASH[r] - (self.HASH[l] * self.POWER[r - l] % self.MOD)
        if data_nut2 < 0:
            data_nut2 += self.MOD
        return data_nut2

# 汎用的な二分探索のテンプレ
# check_func(x) = true となるxの最小値を探索する
# left : check_func(x) = falseとなるx
# right: check_func(x) = true となるx
# search_max: check_func(x) = true となるxの"最大値"を探索する場合はTrue
# check_func: answer <= x であればcheck_func(x) = true となるような関数
def val_nut7(cot_tu86: int, dong_z68: int, check_func, y_chi4:bool=False):
    # ok と ng のどちらが大きいかわからないことを考慮
    while abs(dong_z68 - cot_tu86) > 1:
        z_tmp27 = (cot_tu86 + dong_z68) // 2
    
        if check_func(z_tmp27) ^ y_chi4:
            dong_z68 = z_tmp27
            # print(left, right, mid, 't')
        else:
            cot_tu86 = z_tmp27
            # print(left, right, mid, 'f')

    return cot_tu86 if y_chi4 else dong_z68

def y_gia73():
    N = int(input())
    S = input()

    rs = tam_du65(S, MOD=998244353, BASE=37)

    # 長さLの部分文字列同士が、範囲を重ねず同じ文字列となる場合はTrue,
    # そうでない場合はFalseを返す関数
    def du_cot63(L):
        if L == 0:
            return True
        du_so51 = defaultdict(list)
        for du_y65 in range(N - L + 1):
            data_nut2 = rs.hash(du_y65, du_y65 + L)
            # hashが衝突しても文字列が完全に一致するか分からないので、
            # 衝突した場合は文字列が完全に一致するか調べ、かつ
            # 文字列同士がSの中で重なるような範囲にない場合はOKとする
            for gia_dem21 in du_so51[data_nut2]:
                if gia_dem21+L <= du_y65 and S[du_y65:du_y65+L] == S[gia_dem21:gia_dem21+L]:
                    return True
            du_so51[data_nut2].append(du_y65)

        return False
    # 範囲が重ならないことが条件にあるので、答えは最大でもN // 2（文字列の長さの半分）となる。
    # ただし、二分探索する上で絶対に答えとならない範囲を含めたいので、
    # 探索範囲としてはN // 2 + 1 と、+1しておく。
    ans = val_nut7(0, N // 2 + 1, du_cot63, search_max=True)
    print(ans)

if __name__ == '__main__':
    y_gia73()