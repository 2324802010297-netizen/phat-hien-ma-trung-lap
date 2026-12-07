def doi_co_so(n, co_so):
    chu_so = "0123456789ABCDEF"
    if n == 0:
        return "0"
    ket_qua = ""
    while n > 0:
        ket_qua = chu_so[n % co_so] + ket_qua
        n = n // co_so
    return ket_qua


def dem_bit_mot(n):
    dem = 0
    while n > 0:
        dem += n & 1
        n >>= 1
    return dem


def nhi_phan_sang_thap_phan(chuoi):
    gia_tri = 0
    for ky_tu in chuoi:
        gia_tri = gia_tri * 2 + int(ky_tu)
    return gia_tri


def main():
    for so in [0, 5, 10, 255, 1024]:
        nhi_phan = thap_phan_sang_nhi_phan(so)
        print(so, "->", nhi_phan, "->", nhi_phan_sang_thap_phan(nhi_phan))
        print("  he 8:", doi_co_so(so, 8), "he 16:", doi_co_so(so, 16))
        print("  so bit 1:", dem_bit_mot(so))


def thap_phan_sang_nhi_phan(n):
    if n == 0:
        return "0"
    ket_qua = ""
    while n > 0:
        ket_qua = str(n % 2) + ket_qua
        n = n // 2
    return ket_qua


if __name__ == "__main__":
    main()
