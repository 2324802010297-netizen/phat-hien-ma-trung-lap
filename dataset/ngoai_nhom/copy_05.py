from typing import List


def main():
    so_phan_tu = int(input())
    day_so = [int(v) for v in input().split()]
    so_lan = 0
    hien_tai = day_so
    while tat_ca_chan(hien_tai):
        so_lan += 1
        hien_tai = chia_doi(hien_tai)

    print(so_lan)


def tat_ca_chan(danh_sach: List[int]) -> bool:
    for phan_tu in danh_sach:
        if phan_tu % 2 != 0:
            return False
    return True


def chia_doi(danh_sach: List[int]) -> List[int]:
    return [int(v / 2) for v in danh_sach]


if __name__ == "__main__":
    main()