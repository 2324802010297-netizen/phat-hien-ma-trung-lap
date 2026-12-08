# Bai tap: cac ham tinh tong


def tong_danh_sach(ds):
    tong = 0
    for x in ds:
        tong = tong + x
    return tong


def tong_so_chan(ds):
    tong = 0
    for x in ds:
        if x % 2 == 0:
            tong = tong + x
    return tong


def tong_chu_so(n):
    n = abs(n)
    tong = 0
    while n > 0:
        tong = tong + n % 10
        n = n // 10
    return tong


def tong_1_den_n(n):
    tong = 0
    i = 1
    while i <= n:
        tong = tong + i
        i = i + 1
    return tong


def main():
    ds = [3, 8, 5, 12, 7, 6, 10]
    so = 47295
    n = 100
    print("Danh sach:", ds)
    print("Tong cac phan tu:", tong_danh_sach(ds))
    print("Tong cac so chan:", tong_so_chan(ds))
    print("Tong chu so cua", so, "la", tong_chu_so(so))
    print("Tong tu 1 den", n, "la", tong_1_den_n(n))


main()
