def thuat_toan_z(xau):
    do_dai = len(xau)
    mang_z = [0] * do_dai
    vi_tri = 1
    k = 0
    tam = 0
    while vi_tri < do_dai:
        if vi_tri + mang_z[vi_tri - tam] < tam + mang_z[tam]:
            mang_z[vi_tri] = mang_z[vi_tri - tam]
        else:
            k = max(0, tam + mang_z[tam] - vi_tri)
            while vi_tri + k < do_dai and xau[k] == xau[vi_tri + k]:
                k += 1
            mang_z[vi_tri] = k
            tam = vi_tri
        vi_tri += 1
    mang_z[0] = do_dai
    return mang_z


def giai():
    so_ky_tu = int(input())
    chuoi = input()

    lon_nhat = 0
    bat_dau = 0
    while bat_dau < so_ky_tu:
        mang_z = thuat_toan_z(chuoi[bat_dau:])
        for chi_so, gia_tri in enumerate(mang_z):
            gia_tri_nho = min(gia_tri, chi_so)
            lon_nhat = max(lon_nhat, gia_tri_nho)
        bat_dau += 1
    print(lon_nhat)


if __name__ == "__main__":
    giai()