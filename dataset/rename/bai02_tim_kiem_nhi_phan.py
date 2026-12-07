def muc_dem10(data_mang31, dong_y94):
    for z_ket45 in range(len(data_mang31)):
        if data_mang31[z_ket45] == dong_y94:
            return z_ket45
    return -1


def qua_nut68(data_mang31, dong_y94):
    mang_qua18 = 0
    z_tam78 = len(data_mang31) - 1
    while mang_qua18 <= z_tam78:
        cur_phan57 = (mang_qua18 + z_tam78) // 2
        if data_mang31[cur_phan57] == dong_y94:
            return cur_phan57
        if data_mang31[cur_phan57] < dong_y94:
            mang_qua18 = cur_phan57 + 1
        else:
            z_tam78 = cur_phan57 - 1
    return -1


def cur_muc85(data_mang31, dong_y94, mang_qua18, z_tam78):
    if mang_qua18 > z_tam78:
        return -1
    cur_phan57 = (mang_qua18 + z_tam78) // 2
    if data_mang31[cur_phan57] == dong_y94:
        return cur_phan57
    if data_mang31[cur_phan57] < dong_y94:
        return cur_muc85(data_mang31, dong_y94, cur_phan57 + 1, z_tam78)
    return cur_muc85(data_mang31, dong_y94, mang_qua18, cur_phan57 - 1)


def y_so13(data_mang31, dong_y94):
    idx_dem75 = 0
    for tmp_tu1 in data_mang31:
        if tmp_tu1 == dong_y94:
            idx_dem75 += 1
    return idx_dem75


def ket_so26():
    data_mang31 = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    res_phan43 = [23, 7, 91, 2]
    for dong_y94 in res_phan43:
        du_z92 = muc_dem10(data_mang31, dong_y94)
        tam_res22 = qua_nut68(data_mang31, dong_y94)
        y_z99 = cur_muc85(data_mang31, dong_y94, 0, len(data_mang31) - 1)
        print("Tim", dong_y94, "->", du_z92, tam_res22, y_z99, "so lan:", y_so13(data_mang31, dong_y94))


if __name__ == "__main__":
    ket_so26()
