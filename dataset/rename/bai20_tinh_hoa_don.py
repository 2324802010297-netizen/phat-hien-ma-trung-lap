def dem_hang85(ket_chi21):
    lieu_cot51 = [(50, 1806), (50, 1866), (100, 2167), (100, 2729), (100, 3050)]
    tmp_chi98 = ket_chi21
    cot_cur48 = 0
    for tri_hang24, val_res25 in lieu_cot51:
        if tmp_chi98 <= 0:
            break
        cot_val39 = min(tmp_chi98, tri_hang24)
        cot_cur48 += cot_val39 * val_res25
        tmp_chi98 -= cot_val39
    if tmp_chi98 > 0:
        cot_cur48 += tmp_chi98 * 3151
    return cot_cur48


def nut_muc78(du_dem31, x_dong8):
    return du_dem31 * x_dong8


def x_tmp19(bien_x61, z_cur1, gia_z16):
    ket_chi21 = gia_z16 - z_cur1
    du_dem31 = dem_hang85(ket_chi21)
    du_qua9 = nut_muc78(du_dem31, 0.08)
    return {
        "khach": bien_x61,
        "so_kwh": ket_chi21,
        "tien": du_dem31,
        "thue": du_qua9,
        "tong": du_dem31 + du_qua9,
    }


def y_gia56(khoi_val50):
    print("HOA DON TIEN DIEN")
    print("Khach hang:", khoi_val50["khach"])
    print("Dien tieu thu:", khoi_val50["so_kwh"], "kWh")
    print("Tien dien:", round(khoi_val50["tien"]))
    print("Thue VAT:", round(khoi_val50["thue"]))
    print("Tong cong:", round(khoi_val50["tong"]))


def khoi_bien88():
    phan_val32 = [("Ho Le", 1200, 1350), ("Ho Tran", 500, 920), ("Ho Pham", 80, 110)]
    data_x34 = 0
    for z_x40, qua_lieu62, ket_idx98 in phan_val32:
        khoi_val50 = x_tmp19(z_x40, qua_lieu62, ket_idx98)
        y_gia56(khoi_val50)
        data_x34 += khoi_val50["tong"]
    print("Tong thu:", round(data_x34))


if __name__ == "__main__":
    khoi_bien88()
