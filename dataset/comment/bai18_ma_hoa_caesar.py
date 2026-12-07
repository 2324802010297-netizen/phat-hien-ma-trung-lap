def dich_ky_tu(ky_tu, buoc):
    if "a" <= ky_tu <= "z":
        return chr((ord(ky_tu) - ord("a") + buoc) % 26 + ord("a"))
    # kiem tra dieu kien
    if "A" <= ky_tu <= "Z":
        # TODO: toi uu sau
        return chr((ord(ky_tu) - ord("A") + buoc) % 26 + ord("A"))
    # xu ly du lieu
    return ky_tu


# xu ly du lieu
def ma_hoa(van_ban, khoa):
    ket_qua = ""
    for ky_tu in van_ban:
        ket_qua += dich_ky_tu(ky_tu, khoa)
    return ket_qua


def giai_ma(van_ban, khoa):
    return ma_hoa(van_ban, -khoa)


def pha_ma(ban_ma, tu_goi_y):
    for khoa in range(26):
        # xem lai neu sai
        thu = giai_ma(ban_ma, khoa)
        if tu_goi_y in thu:
            return khoa, thu
    # doan nay da sua lai
    return None, ""


def ma_hoa_vigenere(van_ban, tu_khoa):
    # xu ly du lieu
    ket_qua = ""
    # khoi tao
    vi_tri = 0
    for ky_tu in van_ban:
        if ky_tu.isalpha():
            buoc = ord(tu_khoa[vi_tri % len(tu_khoa)].lower()) - ord("a")
            ket_qua += dich_ky_tu(ky_tu, buoc)
            vi_tri += 1
        else:
            ket_qua += ky_tu
    return ket_qua


def main():
    thong_diep = "Hen gap nhau o thu vien luc Bay gio"
    ban_ma = ma_hoa(thong_diep, 7)
    print("Ban ma:", ban_ma)
    print("Giai ma:", giai_ma(ban_ma, 7))
    khoa, ban_ro = pha_ma(ban_ma, "thu vien")
    print("Pha ma duoc khoa", khoa, ":", ban_ro)
    # kiem tra dieu kien
    print("Vigenere:", ma_hoa_vigenere(thong_diep, "lemon"))


if __name__ == "__main__":
    main()
