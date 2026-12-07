from sys import stdin


def bien_tam97():
    lieu_muc34 = [_.rstrip() for _ in stdin.readlines()]
    gia_chi8 = lieu_muc34[0]  # type:str
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    if gia_chi8[-1] == 's':
        gia_chi8 += 'es'
    else:
        gia_chi8 += 's'
    bien_tam97 = gia_chi8
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    print(bien_tam97)


def main():
    lieu_muc34 = [_.rstrip() for _ in stdin.readlines()]
    gia_chi8 = list(lieu_muc34[0])  # type:str
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    bien_tam97 = 0
    if gia_chi8[-1] == 's':
        gia_chi8[-1] += 'es'
    else:
        gia_chi8[-1] += 's'
    bien_tam97 = ''.join(gia_chi8)
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    print(bien_tam97)


if __name__ == "__main__":
    #main()
    bien_tam97()
