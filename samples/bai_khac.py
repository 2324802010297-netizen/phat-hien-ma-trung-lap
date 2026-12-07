class NganXep:
    def __init__(self):
        self.phan_tu = []

    def day_vao(self, x):
        self.phan_tu.append(x)

    def lay_ra(self):
        if not self.phan_tu:
            raise IndexError("Ngan xep rong")
        return self.phan_tu.pop()

    def rong(self):
        return len(self.phan_tu) == 0


def kiem_tra_ngoac(chuoi):
    cap = {")": "(", "]": "[", "}": "{"}
    ngan_xep = NganXep()
    for ky_tu in chuoi:
        if ky_tu in "([{":
            ngan_xep.day_vao(ky_tu)
        elif ky_tu in cap:
            if ngan_xep.rong() or ngan_xep.lay_ra() != cap[ky_tu]:
                return False
    return ngan_xep.rong()
