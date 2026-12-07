import random


def tam_lieu52(tri_so5, chi_data82, tmp_z38):
    return tmp_z38.randint(tri_so5, chi_data82)


def khoi_item14(idx_val40, cot_du55):
    if idx_val40 < cot_du55:
        return "lon hon"
    if idx_val40 > cot_du55:
        return "nho hon"
    return "dung"


def muc_nut12(tri_so5, chi_data82, cot_du55):
    mang_val86 = 0
    while True:
        mang_val86 += 1
        idx_val40 = (tri_so5 + chi_data82) // 2
        cur_nut9 = khoi_item14(idx_val40, cot_du55)
        print("Lan", mang_val86, "doan", idx_val40, "->", cur_nut9)
        if cur_nut9 == "dung":
            return mang_val86
        if cur_nut9 == "lon hon":
            tri_so5 = idx_val40 + 1
        else:
            chi_data82 = idx_val40 - 1


def gia_so11(mang_val86):
    if mang_val86 <= 3:
        return "Xuat sac"
    if mang_val86 <= 6:
        return "Tot"
    return "Can co gang"


def data_lieu95():
    tmp_z38 = random.Random(42)
    tam_val79 = 0
    for lieu_nut28 in range(3):
        cot_du55 = tam_lieu52(1, 100, tmp_z38)
        print("Van", lieu_nut28 + 1)
        mang_val86 = muc_nut12(1, 100, cot_du55)
        print("Xep hang:", gia_so11(mang_val86))
        tam_val79 += mang_val86
    print("Trung binh so lan doan:", tam_val79 / 3)


if __name__ == "__main__":
    data_lieu95()
