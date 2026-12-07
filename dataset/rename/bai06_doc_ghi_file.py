import os


def tri_nut20(qua_gia82, phan_dong35):
    with open(qua_gia82, "w", encoding="utf-8") as khoi_y15:
        for x_tri88, dem_cur71 in phan_dong35:
            khoi_y15.write(x_tri88 + "," + str(dem_cur71) + "\n")


def phan_z55(qua_gia82):
    qua_z47 = []
    if not os.path.exists(qua_gia82):
        return qua_z47
    with open(qua_gia82, encoding="utf-8") as khoi_y15:
        for phan_tmp17 in khoi_y15:
            phan_tmp17 = phan_tmp17.strip()
            if phan_tmp17 == "":
                continue
            x_tri88, dem_cur71 = phan_tmp17.split(",")
            qua_z47.append((x_tri88, float(dem_cur71)))
    return qua_z47


def tam_lieu38(phan_dong35, dong_tam71):
    tu_hang33 = []
    for x_tri88, dem_cur71 in phan_dong35:
        if dem_cur71 >= dong_tam71:
            tu_hang33.append((x_tri88, dem_cur71))
    return tu_hang33


def muc_hang54(qua_gia82, phan_dong35):
    with open(qua_gia82, "w", encoding="utf-8") as khoi_y15:
        khoi_y15.write("BAO CAO KET QUA\n")
        for x_tri88, dem_cur71 in phan_dong35:
            khoi_y15.write("- " + x_tri88 + ": " + str(dem_cur71) + "\n")
        khoi_y15.write("Tong so: " + str(len(phan_dong35)) + "\n")


def nut_cur87():
    y_z30 = [("An", 7.5), ("Binh", 4.0), ("Cuong", 8.25), ("Dung", 5.0)]
    tri_nut20("diem_tam.txt", y_z30)
    item_cot25 = phan_z55("diem_tam.txt")
    tu_hang33 = tam_lieu38(item_cot25, 5.0)
    muc_hang54("bao_cao_tam.txt", tu_hang33)
    with open("bao_cao_tam.txt", encoding="utf-8") as khoi_y15:
        print(khoi_y15.read())
    os.remove("diem_tam.txt")
    os.remove("bao_cao_tam.txt")


if __name__ == "__main__":
    nut_cur87()
