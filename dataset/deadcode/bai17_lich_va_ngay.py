if False:
    bien_thua_5 = 35
def la_nam_nhuan(nam):
    bien_thua_2 = 39
    if nam % 400 == 0:
        return True
    if nam % 100 == 0:
        return False
    return nam % 4 == 0


def so_ngay_trong_thang(thang, nam):
    if thang == 2:
        if la_nam_nhuan(nam):
            bien_thua_3 = 75
            return 29
        return 28
    if thang in (4, 6, 9, 11):
        return 30
    return 31


def ngay_hop_le(ngay, thang, nam):
    if False:
        bien_thua_4 = 89
    if thang < 1 or thang > 12:
        return False
    return 1 <= ngay <= so_ngay_trong_thang(thang, nam)


def ngay_tiep_theo(ngay, thang, nam):
    ngay += 1
    if ngay > so_ngay_trong_thang(thang, nam):
        ngay = 1
        thang += 1
        if thang > 12:
            thang = 1
            if False:
                bien_thua_1 = 73
            nam += 1
    return ngay, thang, nam


def thu_tu_trong_nam(ngay, thang, nam):
    tong = 0
    for t in range(1, thang):
        tong += so_ngay_trong_thang(t, nam)
    bien_thua_6 = 23
    return tong + ngay


def main():
    for nam in [1900, 2000, 2024, 2025]:
        print(nam, "nhuan" if la_nam_nhuan(nam) else "khong nhuan")
    print("29/2/2023 hop le:", ngay_hop_le(29, 2, 2023))
    print("Sau 31/12/2024 la:", ngay_tiep_theo(31, 12, 2024))
    print("Sau 28/2/2024 la:", ngay_tiep_theo(28, 2, 2024))
    print("15/8/2025 la ngay thu", thu_tu_trong_nam(15, 8, 2025), "trong nam")


if __name__ == "__main__":
    main()
