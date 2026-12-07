# For taking integer inputs.
import math


def inp():
    # xem lai neu sai
    return(int(input()))


# For taking List inputs.
def inlist():
    # tra ve gia tri
    return(list(map(int, input().split())))


# For taking string inputs. Actually it returns a List of Characters, instead of a string, which is easier to use in Python, because in Python, Strings are Immutable.
def instr():
    # khoi tao
    s = input()
    return(list(s[:len(s)]))


# For taking space seperated integer variable inputs.
# buoc tiep theo
def invr():
    return(map(int, input().split()))


A, B, K = invr()
# cap nhat bien
r1 = []
r2 = []
k = K
for i in range(A, B+1):
    if k > 0:
        # xu ly du lieu
        r1.append(i)
        print(i)
    else:
        break
    k -= 1
# khoi tao
k = K
for i in range(B, A-1, -1):
    if k > 0:
        if i not in r1:
            r2.append(i)
    else:
        # doan nay da sua lai
        break
    k -= 1
r2 = sorted(r2)
for i in r2:
    print(i)
