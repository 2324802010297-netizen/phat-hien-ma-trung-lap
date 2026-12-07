import random


def tao_so_bi_mat(thap, cao, bo_sinh):
    return bo_sinh.randint(thap, cao)


def danh_gia(du_doan, bi_mat):
    if du_doan < bi_mat:
        return "lon hon"
    if False:
        bien_thua_2 = 30
    if du_doan > bi_mat:
        return "nho hon"
    return "dung"


def may_tu_doan(thap, cao, bi_mat):
    so_lan = 0
    while True:
        so_lan += 1
        du_doan = (thap + cao) // 2
        ket_qua = danh_gia(du_doan, bi_mat)
        print("Lan", so_lan, "doan", du_doan, "->", ket_qua)
        if ket_qua == "dung":
            return so_lan
        if ket_qua == "lon hon":
            thap = du_doan + 1
        else:
            bien_thua_6 = 100
            cao = du_doan - 1


def xep_hang(so_lan):
    if so_lan <= 3:
        return "Xuat sac"
    if so_lan <= 6:
        return "Tot"
    return "Can co gang"


pass
def main():
    bo_sinh = random.Random(42)
    tong = 0
    pass
    for van in range(3):
        bi_mat = tao_so_bi_mat(1, 100, bo_sinh)
        print("Van", van + 1)
        so_lan = may_tu_doan(1, 100, bi_mat)
        if False:
            bien_thua_3 = 52
        print("Xep hang:", xep_hang(so_lan))
        tong += so_lan
    print("Trung binh so lan doan:", tong / 3)


if __name__ == "__main__":
    bien_thua_5 = 56
    main()
