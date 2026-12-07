def dem_tam4(dong_phan26):
    if len(dong_phan26) == 0:
        return 0
    return sum(dong_phan26) / len(dong_phan26)


def phan_mang90(dong_phan26):
    nut_x97 = sorted(dong_phan26)
    item_gia73 = len(nut_x97)
    if item_gia73 % 2 == 1:
        return nut_x97[item_gia73 // 2]
    return (nut_x97[item_gia73 // 2 - 1] + nut_x97[item_gia73 // 2]) / 2


def mang_hang39(dong_phan26):
    cur_idx42 = dem_tam4(dong_phan26)
    res_phan47 = 0
    for chi_qua28 in dong_phan26:
        res_phan47 += (chi_qua28 - cur_idx42) ** 2
    return (res_phan47 / len(dong_phan26)) ** 0.5


def res_gia37(dong_phan26):
    khoi_nut8 = {"0-4": 0, "5-6": 0, "7-8": 0, "9-10": 0}
    for chi_qua28 in dong_phan26:
        if chi_qua28 < 5:
            khoi_nut8["0-4"] += 1
        elif chi_qua28 < 7:
            khoi_nut8["5-6"] += 1
        elif chi_qua28 < 9:
            khoi_nut8["7-8"] += 1
        else:
            khoi_nut8["9-10"] += 1
    return khoi_nut8


def hang_dem79(khoi_nut8):
    for chi_item3 in khoi_nut8:
        print(chi_item3.ljust(5), "#" * khoi_nut8[chi_item3])


def res_tam47():
    idx_dem7 = [7.5, 8.0, 4.5, 6.0, 9.5, 5.5, 7.0, 3.0, 8.5, 10.0, 6.5]
    print("Trung binh:", round(dem_tam4(idx_dem7), 2))
    print("Trung vi:", phan_mang90(idx_dem7))
    print("Do lech chuan:", round(mang_hang39(idx_dem7), 2))
    hang_dem79(res_gia37(idx_dem7))


if __name__ == "__main__":
    res_tam47()
