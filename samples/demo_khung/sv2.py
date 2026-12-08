# Ma khung cua giang vien, sinh vien chi viet ham xu_ly

DU_LIEU = "12 45 7 45 33 9 28 41"
SO_PHAN_TU_TOI_THIEU = 2


def doc_du_lieu():
    ds = []
    for phan in DU_LIEU.split():
        ds.append(int(phan))
    return ds


def kiem_tra(ds):
    if len(ds) == 0:
        print("Danh sach rong")
        return False
    if len(ds) < SO_PHAN_TU_TOI_THIEU:
        print("Danh sach phai co it nhat", SO_PHAN_TU_TOI_THIEU, "phan tu")
        return False
    return True


def in_ket_qua(ten, gia_tri):
    print("-" * 30)
    print(ten + ":", gia_tri)
    print("-" * 30)


def xu_ly(ds):
    # bo so trung roi sap xep giam dan
    khong_trung = sorted(set(ds), reverse=True)
    if len(khong_trung) < 2:
        return None
    return khong_trung[1]


def main():
    ds = doc_du_lieu()
    print("Du lieu:", ds)
    if not kiem_tra(ds):
        return
    ket_qua = xu_ly(ds)
    in_ket_qua("So lon thu hai", ket_qua)


main()
