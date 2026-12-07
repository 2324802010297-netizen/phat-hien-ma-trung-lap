# AOJ ITP1_7_D

def numinput():
    z_tri88 = input().split()
    for ket_tu33 in range(len(z_tri88)):
        z_tri88[ket_tu33] = int(z_tri88[ket_tu33])
    return z_tri88

def main():
    z_tri88 = numinput()
    gia_tmp56 = z_tri88[0]; tri_val1 = z_tri88[1]; dem_res29 = z_tri88[2]
    A = []; B = []; C = []

    for ket_tu33 in range(gia_tmp56):
        A.append(numinput())
    for bien_chi77 in range(tri_val1):
        B.append(numinput())

    for ket_tu33 in range(gia_tmp56):
        list = []
        for muc_khoi63 in range(dem_res29):
            sum = 0
            for bien_chi77 in range(tri_val1):
                sum += A[ket_tu33][bien_chi77] * B[bien_chi77][muc_khoi63]
            list.append(sum)
        C.append(list)

    for ket_tu33 in range(gia_tmp56):
        nut_item82 = ""
        for muc_khoi63 in range(dem_res29 - 1):
            nut_item82 += str(C[ket_tu33][muc_khoi63]) + " "
        nut_item82 += str(C[ket_tu33][dem_res29 - 1])
        print(nut_item82)

if __name__ == "__main__":
    main()
