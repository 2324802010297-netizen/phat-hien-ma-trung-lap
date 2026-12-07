def tam_idx91(nut_tu94):
    hang_item79 = []
    for tmp_res84 in nut_tu94.split():
        hang_item79.append(int(tmp_res84))
    return hang_item79


def phan_cot28(so_item27):
    z_val94 = len(so_item27)
    for qua_cot32 in range(z_val94 - 1):
        dong_mang26 = False
        for nut_lieu54 in range(z_val94 - 1 - qua_cot32):
            if so_item27[nut_lieu54] > so_item27[nut_lieu54 + 1]:
                res_muc8 = so_item27[nut_lieu54]
                so_item27[nut_lieu54] = so_item27[nut_lieu54 + 1]
                so_item27[nut_lieu54 + 1] = res_muc8
                dong_mang26 = True
        if not dong_mang26:
            break
    return so_item27


def dem_mang70(so_item27):
    for qua_cot32 in range(len(so_item27) - 1):
        if so_item27[qua_cot32] > so_item27[qua_cot32 + 1]:
            return False
    return True


def x_tmp95(so_item27):
    cur_item53 = ""
    for val_lieu81 in so_item27:
        cur_item53 += str(val_lieu81) + " "
    print(cur_item53.strip())


def z_du67():
    val_z98 = "64 34 25 12 22 11 90 5"
    so_item27 = tam_idx91(val_z98)
    print("Mang ban dau:")
    x_tmp95(so_item27)
    phan_cot28(so_item27)
    print("Mang sau khi sap xep:")
    x_tmp95(so_item27)
    if dem_mang70(so_item27):
        print("Mang da tang dan")
    else:
        print("Sap xep bi loi")


if __name__ == "__main__":
    z_du67()
