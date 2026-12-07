def hang_nut97(idx_val49):
    return {"gia_tri": idx_val49, "tiep": None}


def item_data38(qua_y84, idx_val49):
    y_so82 = hang_nut97(idx_val49)
    if qua_y84 is None:
        return y_so82
    khoi_z75 = qua_y84
    while khoi_z75["tiep"] is not None:
        khoi_z75 = khoi_z75["tiep"]
    khoi_z75["tiep"] = y_so82
    return qua_y84


def tri_tam34(qua_y84, idx_val49):
    if qua_y84 is None:
        return None
    if qua_y84["gia_tri"] == idx_val49:
        return qua_y84["tiep"]
    cot_tri51 = qua_y84
    while cot_tri51["tiep"] is not None:
        if cot_tri51["tiep"]["gia_tri"] == idx_val49:
            cot_tri51["tiep"] = cot_tri51["tiep"]["tiep"]
            break
        cot_tri51 = cot_tri51["tiep"]
    return qua_y84


def so_bien39(qua_y84):
    cot_tri51 = None
    khoi_z75 = qua_y84
    while khoi_z75 is not None:
        y_phan82 = khoi_z75["tiep"]
        khoi_z75["tiep"] = cot_tri51
        cot_tri51 = khoi_z75
        khoi_z75 = y_phan82
    return cot_tri51


def mang_tmp66(qua_y84):
    qua_so69 = []
    while qua_y84 is not None:
        qua_so69.append(qua_y84["gia_tri"])
        qua_y84 = qua_y84["tiep"]
    return qua_so69


def gia_du27():
    qua_y84 = None
    for bien_tam10 in [3, 7, 1, 9, 4]:
        qua_y84 = item_data38(qua_y84, bien_tam10)
    print("Danh sach:", mang_tmp66(qua_y84))
    qua_y84 = tri_tam34(qua_y84, 1)
    print("Sau khi xoa 1:", mang_tmp66(qua_y84))
    qua_y84 = so_bien39(qua_y84)
    print("Dao nguoc:", mang_tmp66(qua_y84))


if __name__ == "__main__":
    gia_du27()
