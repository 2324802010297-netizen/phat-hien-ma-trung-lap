from sys import stdin


def to_hop_chap_2(x):
    # so cap 2 phan tu trong x phan tu
    return x * (x - 1) // 2


def main():
    doc_dong = stdin.readline
    chuoi = doc_dong().strip()

    bang_dem = {}
    luy_thua = 1
    du_hien_tai = 0
    vi_tri = len(chuoi) - 1
    while vi_tri >= 0:
        chu_so = int(chuoi[vi_tri])
        du = (chu_so * luy_thua + du_hien_tai) % 2019
        du_hien_tai = du
        luy_thua = luy_thua * 10
        luy_thua = luy_thua % 2019
        if du in bang_dem:
            bang_dem[du] += 1
        else:
            bang_dem[du] = 1
        vi_tri -= 1

    ket_qua = 0
    if 0 in bang_dem:
        ket_qua = bang_dem[0]
    for so_lan in bang_dem.values():
        ket_qua += to_hop_chap_2(so_lan)
    print(ket_qua)


if __name__ == "__main__":
    main()