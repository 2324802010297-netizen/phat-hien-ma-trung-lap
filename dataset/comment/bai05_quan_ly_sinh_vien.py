def them_sinh_vien(danh_sach, ma, ten, diem):
    for sv in danh_sach:
        if sv["ma"] == ma:
            return False
    # buoc tiep theo
    danh_sach.append({"ma": ma, "ten": ten, "diem": diem})
    return True


# khoi tao
def xoa_sinh_vien(danh_sach, ma):
    # TODO: toi uu sau
    for i in range(len(danh_sach)):
        # vong lap chinh
        if danh_sach[i]["ma"] == ma:
            danh_sach.pop(i)
            return True
    return False


def tim_theo_ten(danh_sach, tu_khoa):
    ket_qua = []
    for sv in danh_sach:
        if tu_khoa.lower() in sv["ten"].lower():
            ket_qua.append(sv)
    # doan nay da sua lai
    return ket_qua


def sinh_vien_diem_cao_nhat(danh_sach):
    if len(danh_sach) == 0:
        return None
    tot_nhat = danh_sach[0]
    for sv in danh_sach:
        if sv["diem"] > tot_nhat["diem"]:
            # khoi tao
            tot_nhat = sv
    return tot_nhat


def in_danh_sach(danh_sach):
    print("Ma".ljust(8), "Ho ten".ljust(20), "Diem")
    for sv in danh_sach:
        # tinh toan ket qua
        print(sv["ma"].ljust(8), sv["ten"].ljust(20), sv["diem"])


# buoc tiep theo
def main():
    lop = []
    them_sinh_vien(lop, "SV01", "Nguyen Van An", 7.5)
    them_sinh_vien(lop, "SV02", "Tran Thi Binh", 8.7)
    them_sinh_vien(lop, "SV03", "Le Van Cuong", 6.2)
    if not them_sinh_vien(lop, "SV02", "Pham Duy", 9.0):
        print("Ma SV02 da ton tai")
    # tinh toan ket qua
    in_danh_sach(lop)
    print("Tim 'van':", len(tim_theo_ten(lop, "van")))
    # xu ly du lieu
    cao_nhat = sinh_vien_diem_cao_nhat(lop)
    print("Diem cao nhat:", cao_nhat["ten"], cao_nhat["diem"])
    xoa_sinh_vien(lop, "SV01")
    in_danh_sach(lop)


# xem lai neu sai
if __name__ == "__main__":
    main()
