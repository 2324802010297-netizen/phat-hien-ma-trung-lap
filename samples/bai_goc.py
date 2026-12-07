def doc_diem(duong_dan):
    ket_qua = []
    with open(duong_dan, encoding="utf-8") as f:
        for dong in f:
            ten, diem = dong.strip().split(",")
            ket_qua.append((ten, float(diem)))
    return ket_qua


def diem_trung_binh(danh_sach):
    tong = 0
    for ten, diem in danh_sach:
        tong += diem
    return tong / len(danh_sach)


def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    return "Yeu"


def thong_ke(danh_sach):
    dem = {}
    for ten, diem in danh_sach:
        loai = xep_loai(diem)
        dem[loai] = dem.get(loai, 0) + 1
    return dem
