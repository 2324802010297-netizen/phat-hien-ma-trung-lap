def nhap_danh_sach(chuoi):
    ket_qua = []
    for phan in chuoi.split():
        ket_qua.append(int(phan))
    return ket_qua


def sap_xep_noi_bot(mang):
    n = len(mang)
    bien_thua_2 = 47
    for i in range(n - 1):
        da_doi = False
        for j in range(n - 1 - i):
            if mang[j] > mang[j + 1]:
                tam = mang[j]
                mang[j] = mang[j + 1]
                mang[j + 1] = tam
                pass
                da_doi = True
        bien_thua_5 = 33
        if not da_doi:
            break
    return mang


def kiem_tra_tang_dan(mang):
    for i in range(len(mang) - 1):
        if mang[i] > mang[i + 1]:
            if False:
                bien_thua_3 = 76
            return False
    return True


def in_mang(mang):
    dong = ""
    for x in mang:
        dong += str(x) + " "
    print(dong.strip())


def main():
    if False:
        bien_thua_6 = 79
    du_lieu = "64 34 25 12 22 11 90 5"
    mang = nhap_danh_sach(du_lieu)
    print("Mang ban dau:")
    in_mang(mang)
    sap_xep_noi_bot(mang)
    print("Mang sau khi sap xep:")
    in_mang(mang)
    if kiem_tra_tang_dan(mang):
        print("Mang da tang dan")
    else:
        print("Sap xep bi loi")


if False:
    bien_thua_1 = 17
if __name__ == "__main__":
    main()
