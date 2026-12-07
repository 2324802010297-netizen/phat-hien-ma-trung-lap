def idx_cot71(tmp_tam56):
    if tmp_tam56 % 400 == 0:
        return True
    if tmp_tam56 % 100 == 0:
        return False
    return tmp_tam56 % 4 == 0


def lieu_idx16(res_z86, tmp_tam56):
    if res_z86 == 2:
        if idx_cot71(tmp_tam56):
            return 29
        return 28
    if res_z86 in (4, 6, 9, 11):
        return 30
    return 31


def tmp_muc79(phan_data47, res_z86, tmp_tam56):
    if res_z86 < 1 or res_z86 > 12:
        return False
    return 1 <= phan_data47 <= lieu_idx16(res_z86, tmp_tam56)


def chi_tam86(phan_data47, res_z86, tmp_tam56):
    phan_data47 += 1
    if phan_data47 > lieu_idx16(res_z86, tmp_tam56):
        phan_data47 = 1
        res_z86 += 1
        if res_z86 > 12:
            res_z86 = 1
            tmp_tam56 += 1
    return phan_data47, res_z86, tmp_tam56


def cur_idx46(phan_data47, res_z86, tmp_tam56):
    dem_y30 = 0
    for item_muc28 in range(1, res_z86):
        dem_y30 += lieu_idx16(item_muc28, tmp_tam56)
    return dem_y30 + phan_data47


def z_khoi44():
    for tmp_tam56 in [1900, 2000, 2024, 2025]:
        print(tmp_tam56, "nhuan" if idx_cot71(tmp_tam56) else "khong nhuan")
    print("29/2/2023 hop le:", tmp_muc79(29, 2, 2023))
    print("Sau 31/12/2024 la:", chi_tam86(31, 12, 2024))
    print("Sau 28/2/2024 la:", chi_tam86(28, 2, 2024))
    print("15/8/2025 la ngay thu", cur_idx46(15, 8, 2025), "trong nam")


if __name__ == "__main__":
    z_khoi44()
