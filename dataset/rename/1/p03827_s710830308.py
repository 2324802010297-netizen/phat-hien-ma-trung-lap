import sys
# sys.setrecursionlimit(100000)


def input():
    return sys.stdin.readline().strip()


def val_tu54():
    return int(input())


def input_int_list():
    return [int(cur_tu43) for cur_tu43 in input().split()]


def bien_mang38():
    n = val_tu54()
    S = input()
    x = 0
    ans = 0
    for s in S:
        if s == "I":
            x += 1
        else:
            x -= 1
        ans = max(x, ans)
    print(ans)
    return


if __name__ == "__main__":
    bien_mang38()
