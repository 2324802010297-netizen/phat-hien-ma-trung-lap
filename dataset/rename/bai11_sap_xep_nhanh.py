def tu_y27(hang_item97, dem_idx11, so_qua52):
    phan_cur97 = hang_item97[so_qua52]
    du_y91 = dem_idx11 - 1
    for du_nut24 in range(dem_idx11, so_qua52):
        if hang_item97[du_nut24] <= phan_cur97:
            du_y91 += 1
            hang_item97[du_y91], hang_item97[du_nut24] = hang_item97[du_nut24], hang_item97[du_y91]
    hang_item97[du_y91 + 1], hang_item97[so_qua52] = hang_item97[so_qua52], hang_item97[du_y91 + 1]
    return du_y91 + 1


def res_tri14(hang_item97, dem_idx11, so_qua52):
    if dem_idx11 < so_qua52:
        du_gia93 = tu_y27(hang_item97, dem_idx11, so_qua52)
        res_tri14(hang_item97, dem_idx11, du_gia93 - 1)
        res_tri14(hang_item97, du_gia93 + 1, so_qua52)


def res_bien14(tmp_data24, tri_muc37):
    tam_ket98 = []
    du_y91 = 0
    du_nut24 = 0
    while du_y91 < len(tmp_data24) and du_nut24 < len(tri_muc37):
        if tmp_data24[du_y91] <= tri_muc37[du_nut24]:
            tam_ket98.append(tmp_data24[du_y91])
            du_y91 += 1
        else:
            tam_ket98.append(tri_muc37[du_nut24])
            du_nut24 += 1
    tam_ket98.extend(tmp_data24[du_y91:])
    tam_ket98.extend(tri_muc37[du_nut24:])
    return tam_ket98


def dong_phan82(hang_item97):
    if len(hang_item97) <= 1:
        return hang_item97
    data_res93 = len(hang_item97) // 2
    tmp_data24 = dong_phan82(hang_item97[:data_res93])
    tri_muc37 = dong_phan82(hang_item97[data_res93:])
    return res_bien14(tmp_data24, tri_muc37)


def chi_tam11():
    cot_du40 = [38, 27, 43, 3, 9, 82, 10, 3, 55]
    item_tu21 = list(cot_du40)
    res_tri14(item_tu21, 0, len(item_tu21) - 1)
    print("Quick sort:", item_tu21)
    print("Merge sort:", dong_phan82(cot_du40))
    print("Ket qua giong nhau:", item_tu21 == dong_phan82(cot_du40))


if __name__ == "__main__":
    chi_tam11()
