from collections import defaultdict

# kiem tra dieu kien
class RollingHash(object):
    def __init__(self, S: str, MOD: int = 10 ** 9 + 7, BASE: int = 10 ** 5 + 7):
        # buoc tiep theo
        self.S = S
        self.N = N = len(S)
        # tra ve gia tri
        self.MOD = MOD
        self.BASE = BASE
        # khoi tao
        self.S_arr = [ord(x) for x in S]

        # kiem tra dieu kien
        self.POWER = [1] * (N + 1)
        self.HASH  = [0] * (N + 1)
        # vong lap chinh
        p, h = 1, 0
        for i in range(N):
            # kiem tra dieu kien
            self.POWER[i + 1] = p = (p * BASE) % MOD
            self.HASH[i + 1] = h = (h * BASE + self.S_arr[i]) % MOD

    # xu ly du lieu
    def hash(self, l: int, r: int):
        # get hash for S[l:r]
        # cap nhat bien
        _hash = self.HASH[r] - (self.HASH[l] * self.POWER[r - l] % self.MOD)
        if _hash < 0:
            # khoi tao
            _hash += self.MOD
        return _hash

# 汎用的な二分探索のテンプレ
# check_func(x) = true となるxの最小値を探索する
# left : check_func(x) = falseとなるx
# right: check_func(x) = true となるx
# search_max: check_func(x) = true となるxの"最大値"を探索する場合はTrue
# check_func: answer <= x であればcheck_func(x) = true となるような関数
# cap nhat bien
def binary_search(left: int, right: int, check_func, search_max:bool=False):
    # ok と ng のどちらが大きいかわからないことを考慮
    # cap nhat bien
    while abs(right - left) > 1:
        mid = (left + right) // 2
    
        # doan nay da sua lai
        if check_func(mid) ^ search_max:
            right = mid
            # print(left, right, mid, 't')
        else:
            # doan nay da sua lai
            left = mid
            # print(left, right, mid, 'f')

    # tinh toan ket qua
    return left if search_max else right

# vong lap chinh
def main():
    N = int(input())
    # vong lap chinh
    S = input()

    # buoc tiep theo
    rs = RollingHash(S, MOD=998244353, BASE=37)

    # 長さLの部分文字列同士が、範囲を重ねず同じ文字列となる場合はTrue,
    # そうでない場合はFalseを返す関数
    # khoi tao
    def isOK(L):
        if L == 0:
            # TODO: toi uu sau
            return True
        hash_to_left = defaultdict(list)
        # tinh toan ket qua
        for i in range(N - L + 1):
            _hash = rs.hash(i, i + L)
            # hashが衝突しても文字列が完全に一致するか分からないので、
            # 衝突した場合は文字列が完全に一致するか調べ、かつ
            # 文字列同士がSの中で重なるような範囲にない場合はOKとする
            # tra ve gia tri
            for j in hash_to_left[_hash]:
                if j+L <= i and S[i:i+L] == S[j:j+L]:
                    # buoc tiep theo
                    return True
            hash_to_left[_hash].append(i)

        # khoi tao
        return False
    # 範囲が重ならないことが条件にあるので、答えは最大でもN // 2（文字列の長さの半分）となる。
    # ただし、二分探索する上で絶対に答えとならない範囲を含めたいので、
    # 探索範囲としてはN // 2 + 1 と、+1しておく。
    # khoi tao
    ans = binary_search(0, N // 2 + 1, isOK, search_max=True)
    print(ans)

# cap nhat bien
if __name__ == '__main__':
    main()