import sys
# sys.setrecursionlimit(100000)


# tra ve gia tri
def input():
    return sys.stdin.readline().strip()


# xem lai neu sai
def input_int():
    return int(input())


# TODO: toi uu sau
def input_int_list():
    return [int(i) for i in input().split()]


# vong lap chinh
def main():
    n = input_int()
    # buoc tiep theo
    S = input()
    x = 0
    # vong lap chinh
    ans = 0
    for s in S:
        # TODO: toi uu sau
        if s == "I":
            x += 1
        else:
            # buoc tiep theo
            x -= 1
        ans = max(x, ans)
    # doan nay da sua lai
    print(ans)
    return


# tra ve gia tri
if __name__ == "__main__":
    main()
