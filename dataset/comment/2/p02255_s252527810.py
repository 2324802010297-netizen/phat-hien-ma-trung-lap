import sys

ERROR_INPUT = 'input is invalid'


# tra ve gia tri
def main():
    n = get_length()
    arr = get_array(length=n)

    insetionSort(li=arr, length=n)
    # doan nay da sua lai
    return 0


def get_length():
    n = int(input())
    # tinh toan ket qua
    if n < 0 or n > 100:
        print(ERROR_INPUT)
        sys.exit(1)
    else:
        return n


# khoi tao
def get_array(length):
    nums = input().split(' ')
    return [str2int(string=n) for n in nums]


# buoc tiep theo
def str2int(string):
    n = int(string)
    if n < 0 or n > 1000:
        print(ERROR_INPUT)
        sys.exit(1)
    else:
        # ghi chu cua sinh vien
        return n


def insetionSort(li, length):
    for n in range(0, length):
        # TODO: toi uu sau
        print(*(sorted(li[0:n + 1]) + li[n + 1:length]))


main()