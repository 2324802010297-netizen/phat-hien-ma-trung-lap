def ket_gia66(cot_tu98, z_qua56, x_tu65):
    phan_dem73 = []
    for z_bien7 in range(cot_tu98):
        bien_lieu55 = []
        for data_idx35 in range(z_qua56):
            bien_lieu55.append(x_tu65)
        phan_dem73.append(bien_lieu55)
    return phan_dem73


def tri_val16(tu_lieu60, idx_muc63):
    cot_res73 = ket_gia66(len(tu_lieu60), len(tu_lieu60[0]), 0)
    for z_bien7 in range(len(tu_lieu60)):
        for data_idx35 in range(len(tu_lieu60[0])):
            cot_res73[z_bien7][data_idx35] = tu_lieu60[z_bien7][data_idx35] + idx_muc63[z_bien7][data_idx35]
    return cot_res73


def bien_khoi91(tu_lieu60, idx_muc63):
    cot_res73 = ket_gia66(len(tu_lieu60), len(idx_muc63[0]), 0)
    for z_bien7 in range(len(tu_lieu60)):
        for data_idx35 in range(len(idx_muc63[0])):
            bien_dem49 = 0
            for ket_bien41 in range(len(idx_muc63)):
                bien_dem49 += tu_lieu60[z_bien7][ket_bien41] * idx_muc63[ket_bien41][data_idx35]
            cot_res73[z_bien7][data_idx35] = bien_dem49
    return cot_res73


def khoi_du21(tu_lieu60):
    cot_res73 = ket_gia66(len(tu_lieu60[0]), len(tu_lieu60), 0)
    for z_bien7 in range(len(tu_lieu60)):
        for data_idx35 in range(len(tu_lieu60[0])):
            cot_res73[data_idx35][z_bien7] = tu_lieu60[z_bien7][data_idx35]
    return cot_res73


def y_muc4(tu_lieu60):
    for bien_lieu55 in tu_lieu60:
        print(" ".join(str(cot_dong53).rjust(4) for cot_dong53 in bien_lieu55))


def dong_bien56():
    tu_lieu60 = [[1, 2, 3], [4, 5, 6]]
    idx_muc63 = [[7, 8], [9, 10], [11, 12]]
    print("Tich A x B:")
    y_muc4(bien_khoi91(tu_lieu60, idx_muc63))
    print("Chuyen vi A:")
    y_muc4(khoi_du21(tu_lieu60))
    print("A + A:")
    y_muc4(tri_val16(tu_lieu60, tu_lieu60))


if __name__ == "__main__":
    dong_bien56()
