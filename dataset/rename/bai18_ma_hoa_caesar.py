def res_dong4(tmp_item57, cur_nut84):
    if "a" <= tmp_item57 <= "z":
        return chr((ord(tmp_item57) - ord("a") + cur_nut84) % 26 + ord("a"))
    if "A" <= tmp_item57 <= "Z":
        return chr((ord(tmp_item57) - ord("A") + cur_nut84) % 26 + ord("A"))
    return tmp_item57


def bien_cur47(phan_y13, x_du59):
    so_bien47 = ""
    for tmp_item57 in phan_y13:
        so_bien47 += res_dong4(tmp_item57, x_du59)
    return so_bien47


def so_khoi14(phan_y13, x_du59):
    return bien_cur47(phan_y13, -x_du59)


def phan_hang80(du_lieu82, z_cot41):
    for x_du59 in range(26):
        y_tmp44 = so_khoi14(du_lieu82, x_du59)
        if z_cot41 in y_tmp44:
            return x_du59, y_tmp44
    return None, ""


def mang_phan56(phan_y13, y_gia28):
    so_bien47 = ""
    so_tu55 = 0
    for tmp_item57 in phan_y13:
        if tmp_item57.isalpha():
            cur_nut84 = ord(y_gia28[so_tu55 % len(y_gia28)].lower()) - ord("a")
            so_bien47 += res_dong4(tmp_item57, cur_nut84)
            so_tu55 += 1
        else:
            so_bien47 += tmp_item57
    return so_bien47


def muc_khoi6():
    khoi_so76 = "Hen gap nhau o thu vien luc Bay gio"
    du_lieu82 = bien_cur47(khoi_so76, 7)
    print("Ban ma:", du_lieu82)
    print("Giai ma:", so_khoi14(du_lieu82, 7))
    x_du59, dem_z21 = phan_hang80(du_lieu82, "thu vien")
    print("Pha ma duoc khoa", x_du59, ":", dem_z21)
    print("Vigenere:", mang_phan56(khoi_so76, "lemon"))


if __name__ == "__main__":
    muc_khoi6()
