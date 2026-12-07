def item_cot61(x_du33):
    if x_du33 < 2:
        return False
    mang_dong8 = 2
    while mang_dong8 * mang_dong8 <= x_du33:
        if x_du33 % mang_dong8 == 0:
            return False
        mang_dong8 += 1
    return True


def qua_lieu45(x_mang63):
    y_x85 = [True] * (x_mang63 + 1)
    y_x85[0] = False
    y_x85[1] = False
    du_tri18 = 2
    while du_tri18 * du_tri18 <= x_mang63:
        if y_x85[du_tri18]:
            for y_item30 in range(du_tri18 * du_tri18, x_mang63 + 1, du_tri18):
                y_x85[y_item30] = False
        du_tri18 += 1
    y_dem87 = []
    for phan_tri45 in range(x_mang63 + 1):
        if y_x85[phan_tri45]:
            y_dem87.append(phan_tri45)
    return y_dem87


def khoi_cot70(x_du33):
    val_du26 = []
    tri_tu13 = 2
    while x_du33 > 1:
        while x_du33 % tri_tu13 == 0:
            val_du26.append(tri_tu13)
            x_du33 //= tri_tu13
        tri_tu13 += 1
    return val_du26


def data_tam68(du_x66):
    tu_idx37 = 0
    for phan_tri45 in du_x66:
        if item_cot61(phan_tri45):
            tu_idx37 += phan_tri45
    return tu_idx37


def z_ket40():
    print("Cac so nguyen to <= 50:", qua_lieu45(50))
    for phan_tri45 in [12, 97, 360, 1001]:
        print(phan_tri45, "=", " x ".join(str(gia_khoi41) for gia_khoi41 in khoi_cot70(phan_tri45)))
    print("Tong nguyen to trong 1..30:", data_tam68(range(1, 31)))


if __name__ == "__main__":
    z_ket40()
