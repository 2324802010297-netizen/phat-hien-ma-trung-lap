def res_so13(dem_khoi31):
    if dem_khoi31 == 0:
        return "0"
    gia_qua6 = ""
    while dem_khoi31 > 0:
        gia_qua6 = str(dem_khoi31 % 2) + gia_qua6
        dem_khoi31 = dem_khoi31 // 2
    return gia_qua6


def dong_res65(idx_res11):
    lieu_khoi7 = 0
    for nut_idx7 in idx_res11:
        lieu_khoi7 = lieu_khoi7 * 2 + int(nut_idx7)
    return lieu_khoi7


def lieu_muc54(dem_khoi31, ket_y94):
    cur_lieu77 = "0123456789ABCDEF"
    if dem_khoi31 == 0:
        return "0"
    gia_qua6 = ""
    while dem_khoi31 > 0:
        gia_qua6 = cur_lieu77[dem_khoi31 % ket_y94] + gia_qua6
        dem_khoi31 = dem_khoi31 // ket_y94
    return gia_qua6


def item_gia62(dem_khoi31):
    qua_phan40 = 0
    while dem_khoi31 > 0:
        qua_phan40 += dem_khoi31 & 1
        dem_khoi31 >>= 1
    return qua_phan40


def res_dem67():
    for cur_gia95 in [0, 5, 10, 255, 1024]:
        hang_nut24 = res_so13(cur_gia95)
        print(cur_gia95, "->", hang_nut24, "->", dong_res65(hang_nut24))
        print("  he 8:", lieu_muc54(cur_gia95, 8), "he 16:", lieu_muc54(cur_gia95, 16))
        print("  so bit 1:", item_gia62(cur_gia95))


if __name__ == "__main__":
    res_dem67()
