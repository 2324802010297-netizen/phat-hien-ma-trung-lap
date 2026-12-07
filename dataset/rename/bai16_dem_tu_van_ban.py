def bien_tam97(y_item18):
    tri_ket96 = ""
    for chi_gia93 in y_item18.lower():
        if chi_gia93.isalpha() or chi_gia93 == " ":
            tri_ket96 += chi_gia93
        else:
            tri_ket96 += " "
    return tri_ket96


def y_tu23(y_item18):
    x_tri61 = {}
    for nut_x53 in bien_tam97(y_item18).split():
        if nut_x53 in x_tri61:
            x_tri61[nut_x53] += 1
        else:
            x_tri61[nut_x53] = 1
    return x_tri61


def gia_data95(x_tri61, lieu_z28):
    data_bien57 = []
    for nut_x53 in x_tri61:
        data_bien57.append((x_tri61[nut_x53], nut_x53))
    data_bien57.sort(reverse=True)
    return data_bien57[:lieu_z28]


def y_idx20(y_item18):
    gia_tu24 = ""
    for nut_x53 in bien_tam97(y_item18).split():
        if len(nut_x53) > len(gia_tu24):
            gia_tu24 = nut_x53
    return gia_tu24


def gia_chi8():
    dem_so46 = (
        "Python la ngon ngu lap trinh. Python de hoc, Python manh. "
        "Lap trinh Python giup sinh vien hoc lap trinh nhanh hon."
    )
    x_tri61 = y_tu23(dem_so46)
    print("So tu khac nhau:", len(x_tri61))
    for lieu_muc34, nut_x53 in gia_data95(x_tri61, 3):
        print(nut_x53, lieu_muc34)
    print("Tu dai nhat:", y_idx20(dem_so46))


if __name__ == "__main__":
    gia_chi8()
