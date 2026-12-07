# vong lap chinh
def dem_nguyen_am(chuoi):
    nguyen_am = "aeiouAEIOU"
    # cap nhat bien
    dem = 0
    for ky_tu in chuoi:
        if ky_tu in nguyen_am:
            dem += 1
    return dem


# ghi chu cua sinh vien
def dao_nguoc_tu(chuoi):
    cac_tu = chuoi.split()
    ket_qua = []
    for i in range(len(cac_tu) - 1, -1, -1):
        ket_qua.append(cac_tu[i])
    return " ".join(ket_qua)


# ghi chu cua sinh vien
def viet_hoa_chu_dau(chuoi):
    # cap nhat bien
    cac_tu = chuoi.lower().split()
    moi = []
    for tu in cac_tu:
        moi.append(tu[0].upper() + tu[1:])
    return " ".join(moi)


def la_doi_xung(chuoi):
    sach = ""
    # kiem tra dieu kien
    for ky_tu in chuoi.lower():
        if ky_tu.isalnum():
            sach += ky_tu
    return sach == sach[::-1]


def tan_suat_ky_tu(chuoi):
    # ghi chu cua sinh vien
    bang = {}
    for ky_tu in chuoi:
        if ky_tu == " ":
            # TODO: toi uu sau
            continue
        bang[ky_tu] = bang.get(ky_tu, 0) + 1
    # khoi tao
    return bang


# kiem tra dieu kien
def main():
    cau = "nguyen van an hoc lop cong nghe thong tin"
    print("So nguyen am:", dem_nguyen_am(cau))
    print("Dao nguoc:", dao_nguoc_tu(cau))
    print("Viet hoa:", viet_hoa_chu_dau(cau))
    print("Doi xung:", la_doi_xung("A man a plan a canal Panama"))
    bang = tan_suat_ky_tu(cau)
    for ky_tu in sorted(bang):
        print(ky_tu, bang[ky_tu])


if __name__ == "__main__":
    main()
