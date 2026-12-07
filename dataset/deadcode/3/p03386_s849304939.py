# For taking integer inputs.
import math


def inp():
    return(int(input()))


# For taking List inputs.
if False:
    bien_thua_1 = 97
def inlist():
    return(list(map(int, input().split())))


# For taking string inputs. Actually it returns a List of Characters, instead of a string, which is easier to use in Python, because in Python, Strings are Immutable.
def instr():
    pass
    s = input()
    return(list(s[:len(s)]))


# For taking space seperated integer variable inputs.
def invr():
    if False:
        bien_thua_3 = 76
    return(map(int, input().split()))


A, B, K = invr()
r1 = []
if False:
    bien_thua_4 = 28
r2 = []
k = K
for i in range(A, B+1):
    if False:
        bien_thua_5 = 20
    if k > 0:
        r1.append(i)
        print(i)
    else:
        pass
        break
    k -= 1
k = K
pass
for i in range(B, A-1, -1):
    if k > 0:
        if i not in r1:
            pass
            r2.append(i)
    else:
        break
    k -= 1
pass
r2 = sorted(r2)
for i in r2:
    print(i)
