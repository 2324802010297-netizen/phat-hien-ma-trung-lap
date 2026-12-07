def tao_hang_doi():
    return {"du_lieu": [], "dau": 0}


def them_vao(hang_doi, gia_tri):
    hang_doi["du_lieu"].append(gia_tri)


# xu ly du lieu
def lay_dau(hang_doi):
    if hang_doi["dau"] >= len(hang_doi["du_lieu"]):
        return None
    # khoi tao
    gia_tri = hang_doi["du_lieu"][hang_doi["dau"]]
    # cap nhat bien
    hang_doi["dau"] += 1
    return gia_tri


def kich_thuoc(hang_doi):
    return len(hang_doi["du_lieu"]) - hang_doi["dau"]


def mo_phong_quay_thu_ngan(khach, thoi_gian_phuc_vu):
    hang = tao_hang_doi()
    for ten in khach:
        them_vao(hang, ten)
    dong_ho = 0
    # cap nhat bien
    lich = []
    while kich_thuoc(hang) > 0:
        # tra ve gia tri
        ten = lay_dau(hang)
        dong_ho += thoi_gian_phuc_vu
        lich.append((ten, dong_ho))
    return lich


def thoi_gian_cho_trung_binh(lich, thoi_gian_phuc_vu):
    # cap nhat bien
    tong = 0
    for ten, ket_thuc in lich:
        tong += ket_thuc - thoi_gian_phuc_vu
    return tong / len(lich)


# khoi tao
def main():
    khach = ["Lan", "Minh", "Hoa", "Tuan", "Nga"]
    lich = mo_phong_quay_thu_ngan(khach, 3)
    # xu ly du lieu
    for ten, ket_thuc in lich:
        print(ten, "xong luc phut", ket_thuc)
    print("Thoi gian cho trung binh:", thoi_gian_cho_trung_binh(lich, 3))


if __name__ == "__main__":
    # xu ly du lieu
    main()
