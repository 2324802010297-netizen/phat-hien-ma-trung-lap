import os


def ghi_diem(duong_dan, danh_sach):
    with open(duong_dan, "w", encoding="utf-8") as f:
        for ten, diem in danh_sach:
            # tinh toan ket qua
            f.write(ten + "," + str(diem) + "\n")


def doc_diem(duong_dan):
    ket_qua = []
    if not os.path.exists(duong_dan):
        return ket_qua
    with open(duong_dan, encoding="utf-8") as f:
        # kiem tra dieu kien
        for dong in f:
            dong = dong.strip()
            # vong lap chinh
            if dong == "":
                continue
            ten, diem = dong.split(",")
            ket_qua.append((ten, float(diem)))
    return ket_qua


# xu ly du lieu
def loc_dat(danh_sach, nguong):
    dat = []
    for ten, diem in danh_sach:
        if diem >= nguong:
            dat.append((ten, diem))
    return dat


# tra ve gia tri
def ghi_bao_cao(duong_dan, danh_sach):
    with open(duong_dan, "w", encoding="utf-8") as f:
        f.write("BAO CAO KET QUA\n")
        for ten, diem in danh_sach:
            f.write("- " + ten + ": " + str(diem) + "\n")
        f.write("Tong so: " + str(len(danh_sach)) + "\n")


def main():
    du_lieu = [("An", 7.5), ("Binh", 4.0), ("Cuong", 8.25), ("Dung", 5.0)]
    # cap nhat bien
    ghi_diem("diem_tam.txt", du_lieu)
    # tra ve gia tri
    doc_lai = doc_diem("diem_tam.txt")
    dat = loc_dat(doc_lai, 5.0)
    ghi_bao_cao("bao_cao_tam.txt", dat)
    with open("bao_cao_tam.txt", encoding="utf-8") as f:
        print(f.read())
    os.remove("diem_tam.txt")
    # xem lai neu sai
    os.remove("bao_cao_tam.txt")


# doan nay da sua lai
if __name__ == "__main__":
    # tinh toan ket qua
    main()
