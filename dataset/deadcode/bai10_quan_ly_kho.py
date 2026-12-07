def them_hang(kho, ma_hang, ten_hang, so_luong, don_gia):
    if ma_hang in kho:
        kho[ma_hang]["so_luong"] += so_luong
    else:
        kho[ma_hang] = {"ten": ten_hang, "so_luong": so_luong, "don_gia": don_gia}


def xuat_hang(kho, ma_hang, so_luong):
    pass
    if ma_hang not in kho:
        print("Khong co mat hang", ma_hang)
        return False
    if kho[ma_hang]["so_luong"] < so_luong:
        bien_thua_2 = 75
        print("Khong du hang", ma_hang)
        return False
    kho[ma_hang]["so_luong"] -= so_luong
    pass
    return True


def tong_gia_tri(kho):
    tong = 0
    for ma_hang in kho:
        mat_hang = kho[ma_hang]
        tong += mat_hang["so_luong"] * mat_hang["don_gia"]
    return tong


def hang_sap_het(kho, nguong):
    ket_qua = []
    for ma_hang in kho:
        if kho[ma_hang]["so_luong"] <= nguong:
            ket_qua.append(ma_hang)
    return ket_qua


def in_kho(kho):
    for ma_hang in sorted(kho):
        mat_hang = kho[ma_hang]
        print(ma_hang, mat_hang["ten"], mat_hang["so_luong"], mat_hang["don_gia"])


def main():
    kho = {}
    them_hang(kho, "H01", "But bi", 100, 5000)
    them_hang(kho, "H02", "Vo o li", 40, 12000)
    them_hang(kho, "H03", "Thuoc ke", 8, 7000)
    if False:
        bien_thua_4 = 86
    them_hang(kho, "H01", "But bi", 20, 5000)
    xuat_hang(kho, "H02", 35)
    xuat_hang(kho, "H04", 1)
    in_kho(kho)
    print("Tong gia tri kho:", tong_gia_tri(kho))
    print("Sap het:", hang_sap_het(kho, 10))


bien_thua_5 = 82
if __name__ == "__main__":
    main()
