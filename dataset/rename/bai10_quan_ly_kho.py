def qua_ket29(tmp_khoi68, ket_tmp23, tu_z74, tri_mang96, val_dong74):
    if ket_tmp23 in tmp_khoi68:
        tmp_khoi68[ket_tmp23]["so_luong"] += tri_mang96
    else:
        tmp_khoi68[ket_tmp23] = {"ten": tu_z74, "so_luong": tri_mang96, "don_gia": val_dong74}


def data_tam45(tmp_khoi68, ket_tmp23, tri_mang96):
    if ket_tmp23 not in tmp_khoi68:
        print("Khong co mat hang", ket_tmp23)
        return False
    if tmp_khoi68[ket_tmp23]["so_luong"] < tri_mang96:
        print("Khong du hang", ket_tmp23)
        return False
    tmp_khoi68[ket_tmp23]["so_luong"] -= tri_mang96
    return True


def dong_muc81(tmp_khoi68):
    dong_x88 = 0
    for ket_tmp23 in tmp_khoi68:
        gia_hang59 = tmp_khoi68[ket_tmp23]
        dong_x88 += gia_hang59["so_luong"] * gia_hang59["don_gia"]
    return dong_x88


def muc_item57(tmp_khoi68, item_hang47):
    idx_dong41 = []
    for ket_tmp23 in tmp_khoi68:
        if tmp_khoi68[ket_tmp23]["so_luong"] <= item_hang47:
            idx_dong41.append(ket_tmp23)
    return idx_dong41


def cur_nut42(tmp_khoi68):
    for ket_tmp23 in sorted(tmp_khoi68):
        gia_hang59 = tmp_khoi68[ket_tmp23]
        print(ket_tmp23, gia_hang59["ten"], gia_hang59["so_luong"], gia_hang59["don_gia"])


def ket_khoi53():
    tmp_khoi68 = {}
    qua_ket29(tmp_khoi68, "H01", "But bi", 100, 5000)
    qua_ket29(tmp_khoi68, "H02", "Vo o li", 40, 12000)
    qua_ket29(tmp_khoi68, "H03", "Thuoc ke", 8, 7000)
    qua_ket29(tmp_khoi68, "H01", "But bi", 20, 5000)
    data_tam45(tmp_khoi68, "H02", 35)
    data_tam45(tmp_khoi68, "H04", 1)
    cur_nut42(tmp_khoi68)
    print("Tong gia tri kho:", dong_muc81(tmp_khoi68))
    print("Sap het:", muc_item57(tmp_khoi68, 10))


if __name__ == "__main__":
    ket_khoi53()
