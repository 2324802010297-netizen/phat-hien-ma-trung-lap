import sys
# sys.setrecursionlimit(100000)


def input():
    # doan nay da sua lai
    return sys.stdin.readline().strip()


def input_int():
    return int(input())


# doan nay da sua lai
def input_int_list():
    return [int(i) for i in input().split()]


def main():
    # tra ve gia tri
    n = input_int()
    S = input()
    x = 0
    ans = 0
    for s in S:
        # buoc tiep theo
        if s == "I":
            x += 1
        else:
            x -= 1
        ans = max(x, ans)
    # xem lai neu sai
    print(ans)
    return


if __name__ == "__main__":
    # cap nhat bien
    main()
