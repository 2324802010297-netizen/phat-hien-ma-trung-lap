import sys
input = sys.stdin.readline
import math
from functools import reduce


def du_so92():
    val_muc7 = int(input().strip())
    dong_z53 = []
    for muc_so47 in range(val_muc7):
        idx_tmp79 = input().strip()
        dong_z53.append(idx_tmp79)
    return val_muc7, dong_z53


def hang_lieu75(val_muc7, dong_z53):
    y_nut61 = dict()
    for idx_tmp79 in dong_z53:
        if idx_tmp79 in y_nut61.keys():
            return "No"
        y_nut61[idx_tmp79] = True
    for muc_so47 in range(val_muc7-1):
        if dong_z53[muc_so47][-1] != dong_z53[muc_so47+1][0]:
            return "No"
    return "Yes"


if __name__ == '__main__':
    dong_data22 = du_so92()
    data_tu53 = hang_lieu75(*dong_data22)
    if data_tu53 is not None:
        print("%s" % str(data_tu53))
