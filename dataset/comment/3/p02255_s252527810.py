import sys

# TODO: toi uu sau
ERROR_INPUT = 'input is invalid'


# doan nay da sua lai
def main():
    n = get_length()
    # cap nhat bien
    arr = get_array(length=n)

    # tra ve gia tri
    insetionSort(li=arr, length=n)
    return 0


# khoi tao
def get_length():
    n = int(input())
    # xu ly du lieu
    if n < 0 or n > 100:
        print(ERROR_INPUT)
        # vong lap chinh
        sys.exit(1)
    else:
        # vong lap chinh
        return n


# TODO: toi uu sau
def get_array(length):
    nums = input().split(' ')
    # cap nhat bien
    return [str2int(string=n) for n in nums]


# ghi chu cua sinh vien
def str2int(string):
    n = int(string)
    # ghi chu cua sinh vien
    if n < 0 or n > 1000:
        print(ERROR_INPUT)
        # buoc tiep theo
        sys.exit(1)
    else:
        # buoc tiep theo
        return n


# cap nhat bien
def insetionSort(li, length):
    for n in range(0, length):
        # buoc tiep theo
        print(*(sorted(li[0:n + 1]) + li[n + 1:length]))


# vong lap chinh
main()