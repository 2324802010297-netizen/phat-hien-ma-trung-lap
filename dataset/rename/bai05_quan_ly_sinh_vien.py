def bien_muc79(cot_data18, cur_idx62, item_cur18, val_so65):
    for z_so97 in cot_data18:
        if z_so97["ma"] == cur_idx62:
            return False
    cot_data18.append({"ma": cur_idx62, "ten": item_cur18, "diem": val_so65})
    return True


def val_qua86(cot_data18, cur_idx62):
    for ket_tam78 in range(len(cot_data18)):
        if cot_data18[ket_tam78]["ma"] == cur_idx62:
            cot_data18.pop(ket_tam78)
            return True
    return False


def du_dem99(cot_data18, qua_tri82):
    x_hang50 = []
    for z_so97 in cot_data18:
        if qua_tri82.lower() in z_so97["ten"].lower():
            x_hang50.append(z_so97)
    return x_hang50


def khoi_x49(cot_data18):
    if len(cot_data18) == 0:
        return None
    so_val75 = cot_data18[0]
    for z_so97 in cot_data18:
        if z_so97["diem"] > so_val75["diem"]:
            so_val75 = z_so97
    return so_val75


def qua_mang32(cot_data18):
    print("Ma".ljust(8), "Ho ten".ljust(20), "Diem")
    for z_so97 in cot_data18:
        print(z_so97["ma"].ljust(8), z_so97["ten"].ljust(20), z_so97["diem"])


def data_lieu4():
    item_mang24 = []
    bien_muc79(item_mang24, "SV01", "Nguyen Van An", 7.5)
    bien_muc79(item_mang24, "SV02", "Tran Thi Binh", 8.7)
    bien_muc79(item_mang24, "SV03", "Le Van Cuong", 6.2)
    if not bien_muc79(item_mang24, "SV02", "Pham Duy", 9.0):
        print("Ma SV02 da ton tai")
    qua_mang32(item_mang24)
    print("Tim 'van':", len(du_dem99(item_mang24, "van")))
    du_mang89 = khoi_x49(item_mang24)
    print("Diem cao nhat:", du_mang89["ten"], du_mang89["diem"])
    val_qua86(item_mang24, "SV01")
    qua_mang32(item_mang24)


if __name__ == "__main__":
    data_lieu4()
