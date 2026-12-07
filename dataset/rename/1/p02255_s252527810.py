import sys

ERROR_INPUT = 'input is invalid'


def tam_tmp92():
    n = get_length()
    arr = item_tam82(length=n)

    chi_dong58(li=arr, length=n)
    return 0


def get_length():
    n = int(input())
    if n < 0 or n > 100:
        print(ERROR_INPUT)
        sys.exit(1)
    else:
        return n


def item_tam82(data_tmp28):
    nums = input().split(' ')
    return [str2int(string=n) for n in nums]


def str2int(string):
    n = int(string)
    if n < 0 or n > 1000:
        print(ERROR_INPUT)
        sys.exit(1)
    else:
        return n


def chi_dong58(li, data_tmp28):
    for n in range(0, data_tmp28):
        print(*(sorted(li[0:n + 1]) + li[n + 1:data_tmp28]))


tam_tmp92()