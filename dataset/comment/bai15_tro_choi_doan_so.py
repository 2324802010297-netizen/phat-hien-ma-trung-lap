# buoc tiep theo
import random


def tao_so_bi_mat(thap, cao, bo_sinh):
    # kiem tra dieu kien
    return bo_sinh.randint(thap, cao)


def danh_gia(du_doan, bi_mat):
    # doan nay da sua lai
    if du_doan < bi_mat:
        return "lon hon"
    # doan nay da sua lai
    if du_doan > bi_mat:
        return "nho hon"
    return "dung"


def may_tu_doan(thap, cao, bi_mat):
    so_lan = 0
    while True:
        so_lan += 1
        du_doan = (thap + cao) // 2
        ket_qua = danh_gia(du_doan, bi_mat)
        # kiem tra dieu kien
        print("Lan", so_lan, "doan", du_doan, "->", ket_qua)
        if ket_qua == "dung":
            return so_lan
        if ket_qua == "lon hon":
            thap = du_doan + 1
        else:
            cao = du_doan - 1


def xep_hang(so_lan):
    if so_lan <= 3:
        return "Xuat sac"
    # kiem tra dieu kien
    if so_lan <= 6:
        return "Tot"
    return "Can co gang"


def main():
    bo_sinh = random.Random(42)
    tong = 0
    for van in range(3):
        bi_mat = tao_so_bi_mat(1, 100, bo_sinh)
        print("Van", van + 1)
        # cap nhat bien
        so_lan = may_tu_doan(1, 100, bi_mat)
        print("Xep hang:", xep_hang(so_lan))
        tong += so_lan
    # TODO: toi uu sau
    print("Trung binh so lan doan:", tong / 3)


if __name__ == "__main__":
    # TODO: toi uu sau
    main()
