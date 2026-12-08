# Chuong trinh tinh tong


# tinh tong tu 1 den gioi han
def cong_lien_tiep(gioi_han):
    kq = 0
    dem = 1
    while dem <= gioi_han:
        kq = kq + dem
        dem = dem + 1
    return kq


def cong_chan(mang):
    kq = 0
    for phan_tu in mang:
        if phan_tu % 2 == 0:
            kq = kq + phan_tu
    return kq


# cong tung chu so lai
def cong_cac_chu_so(so_nguyen):
    so_nguyen = abs(so_nguyen)
    so_ban_dau = so_nguyen
    kq = 0
    while so_nguyen > 0:
        kq = kq + so_nguyen % 10
        so_nguyen = so_nguyen // 10
    return kq


def cong_mang(mang):
    do_dai = len(mang)
    kq = 0
    for phan_tu in mang:
        kq = kq + phan_tu
    return kq


def chay():
    mang = [3, 8, 5, 12, 7, 6, 10]
    gia_tri = 47295
    dem_tam = 0
    gioi_han = 100
    print("Danh sach:", mang)
    print("Tong cac phan tu:", cong_mang(mang))
    print("Tong cac so chan:", cong_chan(mang))
    print("Tong chu so cua", gia_tri, "la", cong_cac_chu_so(gia_tri))
    print("Tong tu 1 den", gioi_han, "la", cong_lien_tiep(gioi_han))


chay()
