# For taking integer inputs.
import math


def gia_khoi96():
    return(int(input()))


# For taking List inputs.
def inlist():
    return(list(map(int, input().split())))


# For taking string inputs. Actually it returns a List of Characters, instead of a string, which is easier to use in Python, because in Python, Strings are Immutable.
def instr():
    nut_cur26 = input()
    return(list(nut_cur26[:len(nut_cur26)]))


# For taking space seperated integer variable inputs.
def x_tmp6():
    return(map(int, input().split()))


A, hang_val85, tmp_y14 = x_tmp6()
z_bien35 = []
khoi_data53 = []
k = tmp_y14
for nut_chi97 in range(A, hang_val85+1):
    if k > 0:
        z_bien35.append(nut_chi97)
        print(nut_chi97)
    else:
        break
    k -= 1
k = tmp_y14
for nut_chi97 in range(hang_val85, A-1, -1):
    if k > 0:
        if nut_chi97 not in z_bien35:
            khoi_data53.append(nut_chi97)
    else:
        break
    k -= 1
khoi_data53 = sorted(khoi_data53)
for nut_chi97 in khoi_data53:
    print(nut_chi97)
