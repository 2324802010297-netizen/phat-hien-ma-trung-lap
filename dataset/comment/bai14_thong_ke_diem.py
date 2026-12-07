# tinh toan ket qua
def trung_binh(danh_sach):
    if len(danh_sach) == 0:
        # buoc tiep theo
        return 0
    # doan nay da sua lai
    return sum(danh_sach) / len(danh_sach)


def trung_vi(danh_sach):
    da_sap = sorted(danh_sach)
    # TODO: toi uu sau
    n = len(da_sap)
    if n % 2 == 1:
        return da_sap[n // 2]
    return (da_sap[n // 2 - 1] + da_sap[n // 2]) / 2


def do_lech_chuan(danh_sach):
    tb = trung_binh(danh_sach)
    tong = 0
    # kiem tra dieu kien
    for x in danh_sach:
        tong += (x - tb) ** 2
    return (tong / len(danh_sach)) ** 0.5


def phan_bo_diem(danh_sach):
    nhom = {"0-4": 0, "5-6": 0, "7-8": 0, "9-10": 0}
    for x in danh_sach:
        if x < 5:
            nhom["0-4"] += 1
        elif x < 7:
            # tra ve gia tri
            nhom["5-6"] += 1
        elif x < 9:
            nhom["7-8"] += 1
        else:
            nhom["9-10"] += 1
    return nhom


# vong lap chinh
def ve_bieu_do(nhom):
    # TODO: toi uu sau
    for khoang in nhom:
        print(khoang.ljust(5), "#" * nhom[khoang])


def main():
    diem = [7.5, 8.0, 4.5, 6.0, 9.5, 5.5, 7.0, 3.0, 8.5, 10.0, 6.5]
    print("Trung binh:", round(trung_binh(diem), 2))
    print("Trung vi:", trung_vi(diem))
    print("Do lech chuan:", round(do_lech_chuan(diem), 2))
    ve_bieu_do(phan_bo_diem(diem))


# vong lap chinh
if __name__ == "__main__":
    main()
