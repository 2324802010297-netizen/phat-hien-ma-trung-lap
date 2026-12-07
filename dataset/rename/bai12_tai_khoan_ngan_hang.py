class hang_res32:
    def __init__(self, x_tmp2, chi_y92, qua_dem96):
        self.so_tk = x_tmp2
        self.chu_tk = chi_y92
        self.so_du = qua_dem96
        self.lich_su = []

    def gui_tien(self, data_res28):
        if data_res28 <= 0:
            return False
        self.so_du += data_res28
        self.lich_su.append(("gui", data_res28))
        return True

    def rut_tien(self, data_res28):
        if data_res28 <= 0 or data_res28 > self.so_du:
            return False
        self.so_du -= data_res28
        self.lich_su.append(("rut", data_res28))
        return True


def so_tu32(tri_x8, tmp_data4, data_res28):
    if tri_x8.rut_tien(data_res28):
        tmp_data4.gui_tien(data_res28)
        return True
    return False


def qua_val62(dong_ket11, dong_y78, du_tam80):
    qua_dem96 = dong_ket11.so_du
    for cot_ket64 in range(du_tam80):
        qua_dem96 = qua_dem96 * (1 + dong_y78 / 12)
    return round(qua_dem96, 2)


def mang_bien90(dong_ket11):
    print("Sao ke tai khoan", dong_ket11.so_tk, "-", dong_ket11.chu_tk)
    for ket_nut44, data_res28 in dong_ket11.lich_su:
        print(" ", ket_nut44, data_res28)
    print("  So du:", dong_ket11.so_du)


def y_muc28():
    chi_tu46 = hang_res32("001", "Nguyen An", 5000000)
    val_dem17 = hang_res32("002", "Tran Binh", 1000000)
    chi_tu46.gui_tien(2000000)
    if not chi_tu46.rut_tien(10000000):
        print("Rut tien that bai: khong du so du")
    so_tu32(chi_tu46, val_dem17, 1500000)
    mang_bien90(chi_tu46)
    mang_bien90(val_dem17)
    print("So du B sau 12 thang lai 6%:", qua_val62(val_dem17, 0.06, 12))


if __name__ == "__main__":
    y_muc28()
