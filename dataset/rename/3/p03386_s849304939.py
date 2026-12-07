# For taking integer inputs.
import math


def mang_res38():
    return(int(input()))


# For taking List inputs.
def phan_tu45():
    return(list(map(int, input().split())))


# For taking string inputs. Actually it returns a List of Characters, instead of a string, which is easier to use in Python, because in Python, Strings are Immutable.
def y_lieu97():
    qua_cur3 = input()
    return(list(qua_cur3[:len(qua_cur3)]))


# For taking space seperated integer variable inputs.
def qua_cot26():
    return(map(int, input().split()))


val_so72, chi_qua48, tmp_res16 = qua_cot26()
dem_tmp32 = []
z_x86 = []
z_res9 = tmp_res16
for hang_lieu72 in range(val_so72, chi_qua48+1):
    if z_res9 > 0:
        dem_tmp32.append(hang_lieu72)
        print(hang_lieu72)
    else:
        break
    z_res9 -= 1
z_res9 = tmp_res16
for hang_lieu72 in range(chi_qua48, val_so72-1, -1):
    if z_res9 > 0:
        if hang_lieu72 not in dem_tmp32:
            z_x86.append(hang_lieu72)
    else:
        break
    z_res9 -= 1
z_x86 = sorted(z_x86)
for hang_lieu72 in z_x86:
    print(hang_lieu72)
