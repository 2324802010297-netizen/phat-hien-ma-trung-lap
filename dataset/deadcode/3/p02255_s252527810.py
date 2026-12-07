import sys

ERROR_INPUT = 'input is invalid'


def main():
    bien_thua_1 = 32
    n = get_length()
    arr = get_array(length=n)

    insetionSort(li=arr, length=n)
    if False:
        bien_thua_2 = 83
    return 0


def get_length():
    n = int(input())
    bien_thua_3 = 33
    if n < 0 or n > 100:
        print(ERROR_INPUT)
        sys.exit(1)
    else:
        if False:
            bien_thua_4 = 66
        return n


def get_array(length):
    nums = input().split(' ')
    bien_thua_5 = 83
    return [str2int(string=n) for n in nums]


def str2int(string):
    n = int(string)
    if False:
        bien_thua_6 = 36
    if n < 0 or n > 1000:
        print(ERROR_INPUT)
        sys.exit(1)
    else:
        pass
        return n


def insetionSort(li, length):
    for n in range(0, length):
        pass
        print(*(sorted(li[0:n + 1]) + li[n + 1:length]))


main()