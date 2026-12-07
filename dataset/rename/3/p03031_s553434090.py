import copy
import math
import time
import statistics
import math

# a = get_int()
def cur_idx3():
    return int(input())
# a = get_string()
def cur_res90():
    return input()
# a_list = get_int_list()
def du_muc17():
    return [int(data_tam18) for data_tam18 in input().split()]
# a_list = get_string_list():
def hang_chi56():
    return input().split()
# a, b = get_int_multi()
def mang_dem42():
    return map(int, input().split())
# a_list = get_string_char_list()
def muc_hang37():
    return list(str(input()))
# print("{} {}".format(a, b))
# for num in range(0, a):
# a_list[idx]
# a_list = [0] * a
'''
while (idx < n) and ():

    idx += 1
'''

def khoi_nut90():
    z_du1 = time.time()

    chi_dem71, ket_item55 = mang_dem42()

    tam_chi10 = []

    for val_x38 in range(ket_item55):
        hang_bien20 = du_muc17()
        hang_bien20 = hang_bien20[1:]
        tam_chi10.append(hang_bien20)

    chi_item31 = du_muc17()

    tmp_item26 = 0
    for val_x38 in range(2 ** chi_dem71):
        tam_tri87 = True
        for x_tam96 in range(ket_item55): # 電球ごとに調査
            cur_chi51 = 0
            for bien_dong8 in range(chi_dem71): # スイッチONOFF
                if ((val_x38 >> bien_dong8) & 1):
                    if (bien_dong8+1) in tam_chi10[x_tam96]:
                        cur_chi51 += 1
            if (cur_chi51 % 2 != chi_item31[x_tam96]):
                tam_tri87 = False
                break
        if tam_tri87:
            tmp_item26 += 1

    print(tmp_item26)



if __name__ == '__main__':
    khoi_nut90()


