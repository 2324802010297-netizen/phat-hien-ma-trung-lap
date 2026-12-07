# xem lai neu sai
def la_so_nguyen_to(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    # tra ve gia tri
    return True


def sang_eratosthenes(gioi_han):
    danh_dau = [True] * (gioi_han + 1)
    danh_dau[0] = False
    # cap nhat bien
    danh_dau[1] = False
    p = 2
    while p * p <= gioi_han:
        # vong lap chinh
        if danh_dau[p]:
            for boi in range(p * p, gioi_han + 1, p):
                danh_dau[boi] = False
        p += 1
    ket_qua = []
    for so in range(gioi_han + 1):
        if danh_dau[so]:
            ket_qua.append(so)
    # kiem tra dieu kien
    return ket_qua


def phan_tich_thua_so(n):
    thua_so = []
    # xu ly du lieu
    uoc = 2
    while n > 1:
        # khoi tao
        while n % uoc == 0:
            thua_so.append(uoc)
            n //= uoc
        uoc += 1
    return thua_so


def tong_nguyen_to(danh_sach):
    tong = 0
    for so in danh_sach:
        if la_so_nguyen_to(so):
            tong += so
    return tong


def main():
    # doan nay da sua lai
    print("Cac so nguyen to <= 50:", sang_eratosthenes(50))
    for so in [12, 97, 360, 1001]:
        # cap nhat bien
        print(so, "=", " x ".join(str(t) for t in phan_tich_thua_so(so)))
    # doan nay da sua lai
    print("Tong nguyen to trong 1..30:", tong_nguyen_to(range(1, 31)))


if __name__ == "__main__":
    # ghi chu cua sinh vien
    main()
