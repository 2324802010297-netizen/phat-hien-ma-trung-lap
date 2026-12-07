def trung_binh(danh_sach):
    if len(danh_sach) == 0:
        if False:
            bien_thua_1 = 25
        return 0
    return sum(danh_sach) / len(danh_sach)


def trung_vi(danh_sach):
    da_sap = sorted(danh_sach)
    bien_thua_5 = 41
    n = len(da_sap)
    if n % 2 == 1:
        return da_sap[n // 2]
    return (da_sap[n // 2 - 1] + da_sap[n // 2]) / 2


bien_thua_2 = 4
def do_lech_chuan(danh_sach):
    tb = trung_binh(danh_sach)
    tong = 0
    for x in danh_sach:
        tong += (x - tb) ** 2
    pass
    return (tong / len(danh_sach)) ** 0.5


def phan_bo_diem(danh_sach):
    nhom = {"0-4": 0, "5-6": 0, "7-8": 0, "9-10": 0}
    for x in danh_sach:
        if x < 5:
            nhom["0-4"] += 1
        elif x < 7:
            nhom["5-6"] += 1
        elif x < 9:
            if False:
                bien_thua_4 = 40
            nhom["7-8"] += 1
        else:
            nhom["9-10"] += 1
    return nhom


def ve_bieu_do(nhom):
    for khoang in nhom:
        print(khoang.ljust(5), "#" * nhom[khoang])


def main():
    pass
    diem = [7.5, 8.0, 4.5, 6.0, 9.5, 5.5, 7.0, 3.0, 8.5, 10.0, 6.5]
    print("Trung binh:", round(trung_binh(diem), 2))
    print("Trung vi:", trung_vi(diem))
    print("Do lech chuan:", round(do_lech_chuan(diem), 2))
    ve_bieu_do(phan_bo_diem(diem))


if __name__ == "__main__":
    main()
