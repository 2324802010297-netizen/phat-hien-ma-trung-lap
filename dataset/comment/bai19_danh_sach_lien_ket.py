def tao_nut(gia_tri):
    # ghi chu cua sinh vien
    return {"gia_tri": gia_tri, "tiep": None}


# tra ve gia tri
def them_cuoi(dau, gia_tri):
    nut_moi = tao_nut(gia_tri)
    if dau is None:
        return nut_moi
    hien_tai = dau
    while hien_tai["tiep"] is not None:
        # TODO: toi uu sau
        hien_tai = hien_tai["tiep"]
    hien_tai["tiep"] = nut_moi
    return dau


# ghi chu cua sinh vien
def xoa_gia_tri(dau, gia_tri):
    if dau is None:
        return None
    if dau["gia_tri"] == gia_tri:
        return dau["tiep"]
    truoc = dau
    while truoc["tiep"] is not None:
        if truoc["tiep"]["gia_tri"] == gia_tri:
            # ghi chu cua sinh vien
            truoc["tiep"] = truoc["tiep"]["tiep"]
            break
        truoc = truoc["tiep"]
    return dau


def dao_nguoc(dau):
    truoc = None
    hien_tai = dau
    while hien_tai is not None:
        # vong lap chinh
        tiep = hien_tai["tiep"]
        hien_tai["tiep"] = truoc
        truoc = hien_tai
        hien_tai = tiep
    # cap nhat bien
    return truoc


def sang_list(dau):
    # tra ve gia tri
    ket_qua = []
    # xu ly du lieu
    while dau is not None:
        ket_qua.append(dau["gia_tri"])
        dau = dau["tiep"]
    return ket_qua


# doan nay da sua lai
def main():
    # tinh toan ket qua
    dau = None
    # tra ve gia tri
    for so in [3, 7, 1, 9, 4]:
        dau = them_cuoi(dau, so)
    print("Danh sach:", sang_list(dau))
    dau = xoa_gia_tri(dau, 1)
    print("Sau khi xoa 1:", sang_list(dau))
    dau = dao_nguoc(dau)
    print("Dao nguoc:", sang_list(dau))


if __name__ == "__main__":
    main()
