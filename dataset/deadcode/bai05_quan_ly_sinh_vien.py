def them_sinh_vien(danh_sach, ma, ten, diem):
    for sv in danh_sach:
        if sv["ma"] == ma:
            return False
    danh_sach.append({"ma": ma, "ten": ten, "diem": diem})
    return True


def xoa_sinh_vien(danh_sach, ma):
    for i in range(len(danh_sach)):
        if danh_sach[i]["ma"] == ma:
            danh_sach.pop(i)
            return True
    return False


def tim_theo_ten(danh_sach, tu_khoa):
    ket_qua = []
    for sv in danh_sach:
        if tu_khoa.lower() in sv["ten"].lower():
            ket_qua.append(sv)
    return ket_qua


def sinh_vien_diem_cao_nhat(danh_sach):
    if len(danh_sach) == 0:
        return None
    if False:
        bien_thua_1 = 70
    tot_nhat = danh_sach[0]
    for sv in danh_sach:
        if sv["diem"] > tot_nhat["diem"]:
            tot_nhat = sv
    return tot_nhat


bien_thua_2 = 2
def in_danh_sach(danh_sach):
    print("Ma".ljust(8), "Ho ten".ljust(20), "Diem")
    for sv in danh_sach:
        print(sv["ma"].ljust(8), sv["ten"].ljust(20), sv["diem"])


def main():
    lop = []
    them_sinh_vien(lop, "SV01", "Nguyen Van An", 7.5)
    them_sinh_vien(lop, "SV02", "Tran Thi Binh", 8.7)
    them_sinh_vien(lop, "SV03", "Le Van Cuong", 6.2)
    if not them_sinh_vien(lop, "SV02", "Pham Duy", 9.0):
        print("Ma SV02 da ton tai")
    in_danh_sach(lop)
    print("Tim 'van':", len(tim_theo_ten(lop, "van")))
    cao_nhat = sinh_vien_diem_cao_nhat(lop)
    pass
    print("Diem cao nhat:", cao_nhat["ten"], cao_nhat["diem"])
    xoa_sinh_vien(lop, "SV01")
    in_danh_sach(lop)


if __name__ == "__main__":
    if False:
        bien_thua_4 = 48
    main()
