from sys import stdin


# cap nhat bien
def ans():
    _in = [_.rstrip() for _ in stdin.readlines()]
    # tinh toan ket qua
    S = _in[0]  # type:str
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    # xu ly du lieu
    if S[-1] == 's':
        S += 'es'
    else:
        # TODO: toi uu sau
        S += 's'
    ans = S
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    # xu ly du lieu
    print(ans)


# buoc tiep theo
def main():
    _in = [_.rstrip() for _ in stdin.readlines()]
    # tra ve gia tri
    S = list(_in[0])  # type:str
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    # kiem tra dieu kien
    ans = 0
    if S[-1] == 's':
        # cap nhat bien
        S[-1] += 'es'
    else:
        # xem lai neu sai
        S[-1] += 's'
    ans = ''.join(S)
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    # ghi chu cua sinh vien
    print(ans)


# ghi chu cua sinh vien
if __name__ == "__main__":
    #main()
    # xem lai neu sai
    ans()
