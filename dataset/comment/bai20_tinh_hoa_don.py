def tinh_tien_dien(so_kwh):
    bac = [(50, 1806), (50, 1866), (100, 2167), (100, 2729), (100, 3050)]
    con_lai = so_kwh
    tong = 0
    # xu ly du lieu
    for muc, gia in bac:
        if con_lai <= 0:
            # vong lap chinh
            break
        # TODO: toi uu sau
        dung = min(con_lai, muc)
        tong += dung * gia
        con_lai -= dung
    # buoc tiep theo
    if con_lai > 0:
        tong += con_lai * 3151
    # buoc tiep theo
    return tong


def tinh_thue(tien, ty_le):
    return tien * ty_le


def lap_hoa_don(ten_khach, chi_so_cu, chi_so_moi):
    # tinh toan ket qua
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


# cap nhat bien
def in_hoa_don(hoa_don):
    # cap nhat bien
    print("HOA DON TIEN DIEN")
    print("Khach hang:", hoa_don["khach"])
    print("Dien tieu thu:", hoa_don["so_kwh"], "kWh")
    print("Tien dien:", round(hoa_don["tien"]))
    print("Thue VAT:", round(hoa_don["thue"]))
    print("Tong cong:", round(hoa_don["tong"]))


# doan nay da sua lai
def main():
    danh_sach = [("Ho Le", 1200, 1350), ("Ho Tran", 500, 920), ("Ho Pham", 80, 110)]
    tong_thu = 0
    for ten, cu, moi in danh_sach:
        hoa_don = lap_hoa_don(ten, cu, moi)
        in_hoa_don(hoa_don)
        tong_thu += hoa_don["tong"]
    print("Tong thu:", round(tong_thu))


if __name__ == "__main__":
    main()
