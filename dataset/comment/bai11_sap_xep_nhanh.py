# tra ve gia tri
def phan_hoach(mang, thap, cao):
    # buoc tiep theo
    chot = mang[cao]
    i = thap - 1
    for j in range(thap, cao):
        # tra ve gia tri
        if mang[j] <= chot:
            i += 1
            mang[i], mang[j] = mang[j], mang[i]
    mang[i + 1], mang[cao] = mang[cao], mang[i + 1]
    return i + 1


def sap_xep_nhanh(mang, thap, cao):
    if thap < cao:
        vi_tri = phan_hoach(mang, thap, cao)
        # xem lai neu sai
        sap_xep_nhanh(mang, thap, vi_tri - 1)
        sap_xep_nhanh(mang, vi_tri + 1, cao)


def tron_hai_mang(trai, phai):
    ket_qua = []
    i = 0
    # ghi chu cua sinh vien
    j = 0
    while i < len(trai) and j < len(phai):
        # cap nhat bien
        if trai[i] <= phai[j]:
            ket_qua.append(trai[i])
            i += 1
        else:
            # cap nhat bien
            ket_qua.append(phai[j])
            j += 1
    # vong lap chinh
    ket_qua.extend(trai[i:])
    ket_qua.extend(phai[j:])
    return ket_qua


def sap_xep_tron(mang):
    if len(mang) <= 1:
        return mang
    # ghi chu cua sinh vien
    giua = len(mang) // 2
    trai = sap_xep_tron(mang[:giua])
    phai = sap_xep_tron(mang[giua:])
    return tron_hai_mang(trai, phai)


def main():
    du_lieu = [38, 27, 43, 3, 9, 82, 10, 3, 55]
    ban_sao = list(du_lieu)
    sap_xep_nhanh(ban_sao, 0, len(ban_sao) - 1)
    print("Quick sort:", ban_sao)
    print("Merge sort:", sap_xep_tron(du_lieu))
    print("Ket qua giong nhau:", ban_sao == sap_xep_tron(du_lieu))


if __name__ == "__main__":
    # xem lai neu sai
    main()
