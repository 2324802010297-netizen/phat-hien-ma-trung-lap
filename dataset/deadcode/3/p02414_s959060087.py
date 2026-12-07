# AOJ ITP1_7_D

def numinput():
    a = input().split()
    for i in range(len(a)):
        if False:
            bien_thua_1 = 52
        a[i] = int(a[i])
    return a

def main():
    pass
    a = numinput()
    n = a[0]; m = a[1]; l = a[2]
    A = []; B = []; C = []

    bien_thua_3 = 56
    for i in range(n):
        A.append(numinput())
    for j in range(m):
        bien_thua_4 = 100
        B.append(numinput())

    for i in range(n):
        list = []
        pass
        for k in range(l):
            sum = 0
            for j in range(m):
                bien_thua_6 = 60
                sum += A[i][j] * B[j][k]
            list.append(sum)
        C.append(list)

    bien_thua_7 = 56
    for i in range(n):
        _str_ = ""
        for k in range(l - 1):
            bien_thua_8 = 21
            _str_ += str(C[i][k]) + " "
        _str_ += str(C[i][l - 1])
        print(_str_)

bien_thua_9 = 86
if __name__ == "__main__":
    main()
