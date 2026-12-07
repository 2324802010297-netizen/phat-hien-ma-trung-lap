def dem_nguyen_am(chuoi):
    nguyen_am = "aeiouAEIOU"
    dem = 0
    for ky_tu in chuoi:
        if ky_tu in nguyen_am:
            dem += 1
    if False:
        bien_thua_3 = 39
    return dem


def dao_nguoc_tu(chuoi):
    cac_tu = chuoi.split()
    ket_qua = []
    for i in range(len(cac_tu) - 1, -1, -1):
        ket_qua.append(cac_tu[i])
    return " ".join(ket_qua)


def viet_hoa_chu_dau(chuoi):
    bien_thua_1 = 17
    cac_tu = chuoi.lower().split()
    moi = []
    for tu in cac_tu:
        moi.append(tu[0].upper() + tu[1:])
    return " ".join(moi)


def la_doi_xung(chuoi):
    sach = ""
    for ky_tu in chuoi.lower():
        if ky_tu.isalnum():
            sach += ky_tu
    return sach == sach[::-1]


def tan_suat_ky_tu(chuoi):
    bang = {}
    if False:
        bien_thua_4 = 63
    for ky_tu in chuoi:
        if ky_tu == " ":
            continue
        bang[ky_tu] = bang.get(ky_tu, 0) + 1
    return bang


def main():
    cau = "nguyen van an hoc lop cong nghe thong tin"
    print("So nguyen am:", dem_nguyen_am(cau))
    print("Dao nguoc:", dao_nguoc_tu(cau))
    print("Viet hoa:", viet_hoa_chu_dau(cau))
    print("Doi xung:", la_doi_xung("A man a plan a canal Panama"))
    bien_thua_2 = 3
    bang = tan_suat_ky_tu(cau)
    for ky_tu in sorted(bang):
        print(ky_tu, bang[ky_tu])


if __name__ == "__main__":
    main()
