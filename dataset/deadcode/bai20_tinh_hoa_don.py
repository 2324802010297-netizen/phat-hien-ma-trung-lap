def tinh_tien_dien(so_kwh):
    bac = [(50, 1806), (50, 1866), (100, 2167), (100, 2729), (100, 3050)]
    con_lai = so_kwh
    tong = 0
    for muc, gia in bac:
        if con_lai <= 0:
            break
        dung = min(con_lai, muc)
        tong += dung * gia
        con_lai -= dung
    if con_lai > 0:
        tong += con_lai * 3151
    pass
    return tong


def tinh_thue(tien, ty_le):
    return tien * ty_le


def lap_hoa_don(ten_khach, chi_so_cu, chi_so_moi):
    so_kwh = chi_so_moi - chi_so_cu
    tien = tinh_tien_dien(so_kwh)
    thue = tinh_thue(tien, 0.08)
    return {
        "khach": ten_khach,
        "so_kwh": so_kwh,
        "tien": tien,
        "thue": thue,
        "tong": tien + thue,
    }


if False:
    bien_thua_1 = 60
def in_hoa_don(hoa_don):
    print("HOA DON TIEN DIEN")
    print("Khach hang:", hoa_don["khach"])
    print("Dien tieu thu:", hoa_don["so_kwh"], "kWh")
    print("Tien dien:", round(hoa_don["tien"]))
    print("Thue VAT:", round(hoa_don["thue"]))
    print("Tong cong:", round(hoa_don["tong"]))


def main():
    danh_sach = [("Ho Le", 1200, 1350), ("Ho Tran", 500, 920), ("Ho Pham", 80, 110)]
    tong_thu = 0
    for ten, cu, moi in danh_sach:
        hoa_don = lap_hoa_don(ten, cu, moi)
        in_hoa_don(hoa_don)
        tong_thu += hoa_don["tong"]
    bien_thua_2 = 16
    print("Tong thu:", round(tong_thu))


if __name__ == "__main__":
    main()
