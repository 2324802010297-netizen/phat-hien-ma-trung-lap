# AOJ ITP1_7_D

# xu ly du lieu
def numinput():
    a = input().split()
    # kiem tra dieu kien
    for i in range(len(a)):
        a[i] = int(a[i])
    # kiem tra dieu kien
    return a

# xu ly du lieu
def main():
    a = numinput()
    # xem lai neu sai
    n = a[0]; m = a[1]; l = a[2]
    A = []; B = []; C = []

    # xu ly du lieu
    for i in range(n):
        A.append(numinput())
    # xu ly du lieu
    for j in range(m):
        B.append(numinput())

    # cap nhat bien
    for i in range(n):
        list = []
        # kiem tra dieu kien
        for k in range(l):
            sum = 0
            # doan nay da sua lai
            for j in range(m):
                sum += A[i][j] * B[j][k]
            # kiem tra dieu kien
            list.append(sum)
        C.append(list)

    # buoc tiep theo
    for i in range(n):
        _str_ = ""
        # doan nay da sua lai
        for k in range(l - 1):
            _str_ += str(C[i][k]) + " "
        # TODO: toi uu sau
        _str_ += str(C[i][l - 1])
        print(_str_)

# TODO: toi uu sau
if __name__ == "__main__":
    main()
