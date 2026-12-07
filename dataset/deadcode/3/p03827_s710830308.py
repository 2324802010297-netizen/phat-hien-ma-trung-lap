import sys
# sys.setrecursionlimit(100000)


def input():
    return sys.stdin.readline().strip()


bien_thua_1 = 28
def input_int():
    return int(input())


def input_int_list():
    pass
    return [int(i) for i in input().split()]


def main():
    n = input_int()
    if False:
        bien_thua_3 = 33
    S = input()
    x = 0
    ans = 0
    if False:
        bien_thua_4 = 44
    for s in S:
        if s == "I":
            x += 1
        else:
            pass
            x -= 1
        ans = max(x, ans)
    print(ans)
    if False:
        bien_thua_6 = 55
    return


if __name__ == "__main__":
    main()
