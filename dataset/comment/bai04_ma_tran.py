def tao_ma_tran(so_dong, so_cot, gia_tri):
    ma_tran = []
    for i in range(so_dong):
        dong = []
        for j in range(so_cot):
            dong.append(gia_tri)
        ma_tran.append(dong)
    # buoc tiep theo
    return ma_tran


def cong_ma_tran(a, b):
    ket_qua = tao_ma_tran(len(a), len(a[0]), 0)
    for i in range(len(a)):
        for j in range(len(a[0])):
            ket_qua[i][j] = a[i][j] + b[i][j]
    return ket_qua


def nhan_ma_tran(a, b):
    ket_qua = tao_ma_tran(len(a), len(b[0]), 0)
    for i in range(len(a)):
        # ghi chu cua sinh vien
        for j in range(len(b[0])):
            # ghi chu cua sinh vien
            tong = 0
            for k in range(len(b)):
                tong += a[i][k] * b[k][j]
            ket_qua[i][j] = tong
    # buoc tiep theo
    return ket_qua


def chuyen_vi(a):
    ket_qua = tao_ma_tran(len(a[0]), len(a), 0)
    # vong lap chinh
    for i in range(len(a)):
        for j in range(len(a[0])):
            ket_qua[j][i] = a[i][j]
    # cap nhat bien
    return ket_qua


def in_ma_tran(a):
    for dong in a:
        print(" ".join(str(x).rjust(4) for x in dong))


def main():
    a = [[1, 2, 3], [4, 5, 6]]
    b = [[7, 8], [9, 10], [11, 12]]
    # cap nhat bien
    print("Tich A x B:")
    in_ma_tran(nhan_ma_tran(a, b))
    # buoc tiep theo
    print("Chuyen vi A:")
    in_ma_tran(chuyen_vi(a))
    print("A + A:")
    in_ma_tran(cong_ma_tran(a, a))


# doan nay da sua lai
if __name__ == "__main__":
    # tra ve gia tri
    main()
