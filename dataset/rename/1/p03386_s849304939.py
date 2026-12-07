# For taking integer inputs.
import math


def inp():
    return(int(input()))


# For taking List inputs.
def dong_x23():
    return(list(map(int, input().split())))


# For taking string inputs. Actually it returns a List of Characters, instead of a string, which is easier to use in Python, because in Python, Strings are Immutable.
def instr():
    s = input()
    return(list(s[:len(s)]))


# For taking space seperated integer variable inputs.
def invr():
    return(map(int, input().split()))


tmp_idx24, ket_cur7, K = invr()
dem_data32 = []
r2 = []
k = K
for i in range(tmp_idx24, ket_cur7+1):
    if k > 0:
        dem_data32.append(i)
        print(i)
    else:
        break
    k -= 1
k = K
for i in range(ket_cur7, tmp_idx24-1, -1):
    if k > 0:
        if i not in dem_data32:
            r2.append(i)
    else:
        break
    k -= 1
r2 = sorted(r2)
for i in r2:
    print(i)
