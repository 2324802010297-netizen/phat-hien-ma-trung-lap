import sys

ERROR_INPUT = 'input is invalid'


def y_tri28():
    khoi_tam71 = gia_val29()
    nut_cot7 = bien_du87(length=khoi_tam71)

    insetionSort(li=nut_cot7, length=khoi_tam71)
    return 0


def gia_val29():
    khoi_tam71 = int(input())
    if khoi_tam71 < 0 or khoi_tam71 > 100:
        print(ERROR_INPUT)
        sys.exit(1)
    else:
        return khoi_tam71


def bien_du87(length):
    tam_y2 = input().split(' ')
    return [val_hang54(string=khoi_tam71) for khoi_tam71 in tam_y2]


def val_hang54(string):
    khoi_tam71 = int(string)
    if khoi_tam71 < 0 or khoi_tam71 > 1000:
        print(ERROR_INPUT)
        sys.exit(1)
    else:
        return khoi_tam71


def insetionSort(val_tu46, length):
    for khoi_tam71 in range(0, length):
        print(*(sorted(val_tu46[0:khoi_tam71 + 1]) + val_tu46[khoi_tam71 + 1:length]))


y_tri28()