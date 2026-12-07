def chi_hang35():
    return {"du_lieu": [], "dau": 0}


def z_phan32(so_ket1, so_dong16):
    so_ket1["du_lieu"].append(so_dong16)


def ket_nut53(so_ket1):
    if so_ket1["dau"] >= len(so_ket1["du_lieu"]):
        return None
    so_dong16 = so_ket1["du_lieu"][so_ket1["dau"]]
    so_ket1["dau"] += 1
    return so_dong16


def cur_z26(so_ket1):
    return len(so_ket1["du_lieu"]) - so_ket1["dau"]


def val_hang97(x_tam27, phan_nut3):
    tam_so93 = chi_hang35()
    for tmp_cur81 in x_tam27:
        z_phan32(tam_so93, tmp_cur81)
    phan_dem44 = 0
    khoi_dong11 = []
    while cur_z26(tam_so93) > 0:
        tmp_cur81 = ket_nut53(tam_so93)
        phan_dem44 += phan_nut3
        khoi_dong11.append((tmp_cur81, phan_dem44))
    return khoi_dong11


def lieu_item26(khoi_dong11, phan_nut3):
    z_item17 = 0
    for tmp_cur81, val_so21 in khoi_dong11:
        z_item17 += val_so21 - phan_nut3
    return z_item17 / len(khoi_dong11)


def val_x54():
    x_tam27 = ["Lan", "Minh", "Hoa", "Tuan", "Nga"]
    khoi_dong11 = val_hang97(x_tam27, 3)
    for tmp_cur81, val_so21 in khoi_dong11:
        print(tmp_cur81, "xong luc phut", val_so21)
    print("Thoi gian cho trung binh:", lieu_item26(khoi_dong11, 3))


if __name__ == "__main__":
    val_x54()
