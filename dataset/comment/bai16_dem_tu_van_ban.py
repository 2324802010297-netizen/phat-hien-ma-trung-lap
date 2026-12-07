def lam_sach(van_ban):
    ket_qua = ""
    # xu ly du lieu
    for ky_tu in van_ban.lower():
        if ky_tu.isalpha() or ky_tu == " ":
            ket_qua += ky_tu
        else:
            # xu ly du lieu
            ket_qua += " "
    return ket_qua


# ghi chu cua sinh vien
def dem_tu(van_ban):
    bang = {}
    for tu in lam_sach(van_ban).split():
        if tu in bang:
            bang[tu] += 1
        else:
            bang[tu] = 1
    return bang


def tu_pho_bien(bang, so_luong):
    cap = []
    # TODO: toi uu sau
    for tu in bang:
        cap.append((bang[tu], tu))
    cap.sort(reverse=True)
    return cap[:so_luong]


def tu_dai_nhat(van_ban):
    # vong lap chinh
    dai_nhat = ""
    for tu in lam_sach(van_ban).split():
        # ghi chu cua sinh vien
        if len(tu) > len(dai_nhat):
            dai_nhat = tu
    return dai_nhat


# kiem tra dieu kien
def main():
    doan_van = (
        "Python la ngon ngu lap trinh. Python de hoc, Python manh. "
        "Lap trinh Python giup sinh vien hoc lap trinh nhanh hon."
    )
    bang = dem_tu(doan_van)
    # vong lap chinh
    print("So tu khac nhau:", len(bang))
    for so_lan, tu in tu_pho_bien(bang, 3):
        print(tu, so_lan)
    print("Tu dai nhat:", tu_dai_nhat(doan_van))


if __name__ == "__main__":
    main()
