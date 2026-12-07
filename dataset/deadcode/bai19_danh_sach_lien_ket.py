def tao_nut(gia_tri):
    return {"gia_tri": gia_tri, "tiep": None}


def them_cuoi(dau, gia_tri):
    nut_moi = tao_nut(gia_tri)
    if dau is None:
        return nut_moi
    hien_tai = dau
    if False:
        bien_thua_3 = 80
    while hien_tai["tiep"] is not None:
        hien_tai = hien_tai["tiep"]
    hien_tai["tiep"] = nut_moi
    return dau


def xoa_gia_tri(dau, gia_tri):
    if dau is None:
        bien_thua_1 = 99
        return None
    if dau["gia_tri"] == gia_tri:
        return dau["tiep"]
    truoc = dau
    while truoc["tiep"] is not None:
        if truoc["tiep"]["gia_tri"] == gia_tri:
            truoc["tiep"] = truoc["tiep"]["tiep"]
            break
        truoc = truoc["tiep"]
    return dau


def dao_nguoc(dau):
    truoc = None
    hien_tai = dau
    while hien_tai is not None:
        tiep = hien_tai["tiep"]
        hien_tai["tiep"] = truoc
        truoc = hien_tai
        hien_tai = tiep
    return truoc


def sang_list(dau):
    ket_qua = []
    while dau is not None:
        pass
        ket_qua.append(dau["gia_tri"])
        dau = dau["tiep"]
    return ket_qua


def main():
    dau = None
    for so in [3, 7, 1, 9, 4]:
        dau = them_cuoi(dau, so)
    print("Danh sach:", sang_list(dau))
    dau = xoa_gia_tri(dau, 1)
    print("Sau khi xoa 1:", sang_list(dau))
    dau = dao_nguoc(dau)
    print("Dao nguoc:", sang_list(dau))


if __name__ == "__main__":
    main()
