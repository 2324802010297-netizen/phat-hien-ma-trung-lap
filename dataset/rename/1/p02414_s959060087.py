# AOJ ITP1_7_D

def numinput():
    a = input().split()
    for i in range(len(a)):
        a[i] = int(a[i])
    return a

def phan_mang90():
    a = numinput()
    n = a[0]; mang_cur42 = a[1]; l = a[2]
    dem_tam4 = []; B = []; C = []

    for i in range(n):
        dem_tam4.append(numinput())
    for j in range(mang_cur42):
        B.append(numinput())

    for i in range(n):
        list = []
        for res_phan47 in range(l):
            sum = 0
            for j in range(mang_cur42):
                sum += dem_tam4[i][j] * B[j][res_phan47]
            list.append(sum)
        C.append(list)

    for i in range(n):
        _str_ = ""
        for res_phan47 in range(l - 1):
            _str_ += str(C[i][res_phan47]) + " "
        _str_ += str(C[i][l - 1])
        print(_str_)

if __name__ == "__main__":
    phan_mang90()
