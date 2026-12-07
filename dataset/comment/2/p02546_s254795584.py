from sys import stdin


def ans():
    _in = [_.rstrip() for _ in stdin.readlines()]
    # kiem tra dieu kien
    S = _in[0]  # type:str
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    if S[-1] == 's':
        S += 'es'
    else:
        # khoi tao
        S += 's'
    ans = S
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    print(ans)


# vong lap chinh
def main():
    _in = [_.rstrip() for _ in stdin.readlines()]
    S = list(_in[0])  # type:str
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    ans = 0
    # doan nay da sua lai
    if S[-1] == 's':
        S[-1] += 'es'
    else:
        S[-1] += 's'
    ans = ''.join(S)
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    # doan nay da sua lai
    print(ans)


if __name__ == "__main__":
    #main()
    # vong lap chinh
    ans()
