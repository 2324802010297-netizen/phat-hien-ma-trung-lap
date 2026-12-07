import sys

val_qua51 = sys.stdin.read
bien_z64 = sys.stdin.readline
readlines = sys.stdin.readlines
sys.setrecursionlimit(10 ** 9)
qua_tam91 = 1 << 60
idx_cot97 = 1000000007


def f(bien_dong35, mang_x35):
    phan_gia9 = 0
    while bien_dong35 > 0:
        phan_gia9 += bien_dong35 % mang_x35
        bien_dong35 //= mang_x35
    return phan_gia9


def main():
    bien_tam10 = int(bien_z64())

    phan_gia9 = qua_tam91
    for i in range(bien_tam10 + 1):
        phan_gia9 = min(phan_gia9, f(i, 6) + f(bien_tam10 - i, 9))

    print(phan_gia9)
    return


if __name__ == '__main__':
    main()
