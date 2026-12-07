def x_res80(z_du1):
    data_tmp28 = "aeiouAEIOU"
    tu_tri14 = 0
    for x_dem60 in z_du1:
        if x_dem60 in data_tmp28:
            tu_tri14 += 1
    return tu_tri14


def bien_qua4(z_du1):
    gia_khoi14 = z_du1.split()
    dem_dong27 = []
    for y_khoi94 in range(len(gia_khoi14) - 1, -1, -1):
        dem_dong27.append(gia_khoi14[y_khoi94])
    return " ".join(dem_dong27)


def tu_mang51(z_du1):
    gia_khoi14 = z_du1.lower().split()
    x_tam92 = []
    for z_phan27 in gia_khoi14:
        x_tam92.append(z_phan27[0].upper() + z_phan27[1:])
    return " ".join(x_tam92)


def tu_nut41(z_du1):
    chi_dong58 = ""
    for x_dem60 in z_du1.lower():
        if x_dem60.isalnum():
            chi_dong58 += x_dem60
    return chi_dong58 == chi_dong58[::-1]


def res_muc77(z_du1):
    data_khoi81 = {}
    for x_dem60 in z_du1:
        if x_dem60 == " ":
            continue
        data_khoi81[x_dem60] = data_khoi81.get(x_dem60, 0) + 1
    return data_khoi81


def qua_item59():
    cot_tu70 = "nguyen van an hoc lop cong nghe thong tin"
    print("So nguyen am:", x_res80(cot_tu70))
    print("Dao nguoc:", bien_qua4(cot_tu70))
    print("Viet hoa:", tu_mang51(cot_tu70))
    print("Doi xung:", tu_nut41("A man a plan a canal Panama"))
    data_khoi81 = res_muc77(cot_tu70)
    for x_dem60 in sorted(data_khoi81):
        print(x_dem60, data_khoi81[x_dem60])


if __name__ == "__main__":
    qua_item59()
