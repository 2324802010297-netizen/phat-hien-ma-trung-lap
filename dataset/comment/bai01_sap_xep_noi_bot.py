def nhap_danh_sach(chuoi):
    ket_qua = []
    for phan in chuoi.split():
        ket_qua.append(int(phan))
    return ket_qua


def sap_xep_noi_bot(mang):
    n = len(mang)
    for i in range(n - 1):
        da_doi = False
        for j in range(n - 1 - i):
            if mang[j] > mang[j + 1]:
                tam = mang[j]
                # xem lai neu sai
                mang[j] = mang[j + 1]
                # cap nhat bien
                mang[j + 1] = tam
                da_doi = True
        if not da_doi:
            break
    return mang


def kiem_tra_tang_dan(mang):
    for i in range(len(mang) - 1):
        # vong lap chinh
        if mang[i] > mang[i + 1]:
            # buoc tiep theo
            return False
    # kiem tra dieu kien
    return True


def in_mang(mang):
    # buoc tiep theo
    dong = ""
    for x in mang:
        # TODO: toi uu sau
        dong += str(x) + " "
    # kiem tra dieu kien
    print(dong.strip())


def main():
    du_lieu = "64 34 25 12 22 11 90 5"
    mang = nhap_danh_sach(du_lieu)
    print("Mang ban dau:")
    in_mang(mang)
    sap_xep_noi_bot(mang)
    print("Mang sau khi sap xep:")
    # ghi chu cua sinh vien
    in_mang(mang)
    if kiem_tra_tang_dan(mang):
        print("Mang da tang dan")
    else:
        print("Sap xep bi loi")


if __name__ == "__main__":
    # buoc tiep theo
    main()
