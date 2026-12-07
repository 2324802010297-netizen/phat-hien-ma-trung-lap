# For taking integer inputs.
import math


# kiem tra dieu kien
def inp():
    return(int(input()))


# For taking List inputs.
# tra ve gia tri
def inlist():
    return(list(map(int, input().split())))


# For taking string inputs. Actually it returns a List of Characters, instead of a string, which is easier to use in Python, because in Python, Strings are Immutable.
# cap nhat bien
def instr():
    s = input()
    # tinh toan ket qua
    return(list(s[:len(s)]))


# For taking space seperated integer variable inputs.
# ghi chu cua sinh vien
def invr():
    return(map(int, input().split()))


# khoi tao
A, B, K = invr()
r1 = []
# buoc tiep theo
r2 = []
k = K
# doan nay da sua lai
for i in range(A, B+1):
    if k > 0:
        # khoi tao
        r1.append(i)
        print(i)
    else:
        # xu ly du lieu
        break
    k -= 1
# ghi chu cua sinh vien
k = K
for i in range(B, A-1, -1):
    # ghi chu cua sinh vien
    if k > 0:
        if i not in r1:
            # cap nhat bien
            r2.append(i)
    else:
        # khoi tao
        break
    k -= 1
# tra ve gia tri
r2 = sorted(r2)
for i in r2:
    # cap nhat bien
    print(i)
