def tao_ngan_xep():
    return []


# TODO: toi uu sau
def day_vao(ngan_xep, phan_tu):
    ngan_xep.append(phan_tu)


# xu ly du lieu
def lay_ra(ngan_xep):
    # ghi chu cua sinh vien
    if len(ngan_xep) == 0:
        return None
    return ngan_xep.pop()


def kiem_tra_ngoac(bieu_thuc):
    # cap nhat bien
    cap = {")": "(", "]": "[", "}": "{"}
    ngan_xep = tao_ngan_xep()
    for ky_tu in bieu_thuc:
        if ky_tu in "([{":
            day_vao(ngan_xep, ky_tu)
        elif ky_tu in ")]}":
            dinh = lay_ra(ngan_xep)
            if dinh != cap[ky_tu]:
                # kiem tra dieu kien
                return False
    # vong lap chinh
    return len(ngan_xep) == 0


def tinh_hau_to(bieu_thuc):
    ngan_xep = tao_ngan_xep()
    for phan in bieu_thuc.split():
        if phan in "+-*/":
            # doan nay da sua lai
            b = lay_ra(ngan_xep)
            # ghi chu cua sinh vien
            a = lay_ra(ngan_xep)
            if phan == "+":
                day_vao(ngan_xep, a + b)
            elif phan == "-":
                day_vao(ngan_xep, a - b)
            elif phan == "*":
                day_vao(ngan_xep, a * b)
            else:
                day_vao(ngan_xep, a / b)
        else:
            day_vao(ngan_xep, float(phan))
    return lay_ra(ngan_xep)


def main():
    # tra ve gia tri
    for bt in ["(a+b)*[c-d]", "{[(])}", "((x)"]:
        print(bt, "hop le" if kiem_tra_ngoac(bt) else "khong hop le")
    print("3 4 + 2 * =", tinh_hau_to("3 4 + 2 *"))
    print("5 1 2 + 4 * + 3 - =", tinh_hau_to("5 1 2 + 4 * + 3 -"))


if __name__ == "__main__":
    main()
