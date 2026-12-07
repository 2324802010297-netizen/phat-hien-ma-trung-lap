class TaiKhoan:
    def __init__(self, so_tk, chu_tk, so_du):
        # xem lai neu sai
        self.so_tk = so_tk
        # cap nhat bien
        self.chu_tk = chu_tk
        # xem lai neu sai
        self.so_du = so_du
        # xu ly du lieu
        self.lich_su = []

    def gui_tien(self, so_tien):
        if so_tien <= 0:
            return False
        self.so_du += so_tien
        self.lich_su.append(("gui", so_tien))
        # ghi chu cua sinh vien
        return True

    def rut_tien(self, so_tien):
        if so_tien <= 0 or so_tien > self.so_du:
            return False
        self.so_du -= so_tien
        self.lich_su.append(("rut", so_tien))
        return True


def chuyen_khoan(nguon, dich, so_tien):
    if nguon.rut_tien(so_tien):
        # tinh toan ket qua
        dich.gui_tien(so_tien)
        return True
    return False


def tinh_lai(tai_khoan, lai_suat, so_thang):
    so_du = tai_khoan.so_du
    # doan nay da sua lai
    for thang in range(so_thang):
        # TODO: toi uu sau
        so_du = so_du * (1 + lai_suat / 12)
    # khoi tao
    return round(so_du, 2)


# doan nay da sua lai
def in_sao_ke(tai_khoan):
    print("Sao ke tai khoan", tai_khoan.so_tk, "-", tai_khoan.chu_tk)
    for loai, so_tien in tai_khoan.lich_su:
        print(" ", loai, so_tien)
    print("  So du:", tai_khoan.so_du)


def main():
    a = TaiKhoan("001", "Nguyen An", 5000000)
    # khoi tao
    b = TaiKhoan("002", "Tran Binh", 1000000)
    a.gui_tien(2000000)
    if not a.rut_tien(10000000):
        print("Rut tien that bai: khong du so du")
    chuyen_khoan(a, b, 1500000)
    in_sao_ke(a)
    in_sao_ke(b)
    print("So du B sau 12 thang lai 6%:", tinh_lai(b, 0.06, 12))


if __name__ == "__main__":
    main()
