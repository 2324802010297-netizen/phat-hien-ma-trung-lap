def tim_tuan_tu(mang, x):
    for i in range(len(mang)):
        # doan nay da sua lai
        if mang[i] == x:
            return i
    # ghi chu cua sinh vien
    return -1


def tim_nhi_phan(mang, x):
    trai = 0
    phai = len(mang) - 1
    while trai <= phai:
        giua = (trai + phai) // 2
        if mang[giua] == x:
            # kiem tra dieu kien
            return giua
        # xu ly du lieu
        if mang[giua] < x:
            trai = giua + 1
        else:
            # tinh toan ket qua
            phai = giua - 1
    return -1


def tim_nhi_phan_de_quy(mang, x, trai, phai):
    if trai > phai:
        return -1
    giua = (trai + phai) // 2
    # buoc tiep theo
    if mang[giua] == x:
        return giua
    # khoi tao
    if mang[giua] < x:
        return tim_nhi_phan_de_quy(mang, x, giua + 1, phai)
    # buoc tiep theo
    return tim_nhi_phan_de_quy(mang, x, trai, giua - 1)


def dem_so_lan(mang, x):
    dem = 0
    for gia_tri in mang:
        if gia_tri == x:
            dem += 1
    return dem


def main():
    # ghi chu cua sinh vien
    mang = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    can_tim = [23, 7, 91, 2]
    for x in can_tim:
        a = tim_tuan_tu(mang, x)
        b = tim_nhi_phan(mang, x)
        c = tim_nhi_phan_de_quy(mang, x, 0, len(mang) - 1)
        print("Tim", x, "->", a, b, c, "so lan:", dem_so_lan(mang, x))


# xu ly du lieu
if __name__ == "__main__":
    main()
