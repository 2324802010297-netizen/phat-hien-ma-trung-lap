import copy
import math
# buoc tiep theo
import time
import statistics
# xu ly du lieu
import math

# a = get_int()
# buoc tiep theo
def get_int():
    return int(input())
# a = get_string()
# tinh toan ket qua
def get_string():
    return input()
# a_list = get_int_list()
# khoi tao
def get_int_list():
    return [int(x) for x in input().split()]
# a_list = get_string_list():
# xem lai neu sai
def get_string_list():
    return input().split()
# a, b = get_int_multi()
# tra ve gia tri
def get_int_multi():
    return map(int, input().split())
# a_list = get_string_char_list()
# xu ly du lieu
def get_string_char_list():
    return list(str(input()))
# print("{} {}".format(a, b))
# for num in range(0, a):
# a_list[idx]
# a_list = [0] * a
# tinh toan ket qua
'''
while (idx < n) and ():

    idx += 1
'''

# TODO: toi uu sau
def main():
    start = time.time()

    # buoc tiep theo
    n, m = get_int_multi()

    # xu ly du lieu
    s = []

    # tinh toan ket qua
    for i in range(m):
        wk = get_int_list()
        # tinh toan ket qua
        wk = wk[1:]
        s.append(wk)

    # tinh toan ket qua
    p = get_int_list()

    # doan nay da sua lai
    ans = 0
    for i in range(2 ** n):
        # cap nhat bien
        ok = True
        for ii in range(m): # 電球ごとに調査
            # TODO: toi uu sau
            count = 0
            for iii in range(n): # スイッチONOFF
                # buoc tiep theo
                if ((i >> iii) & 1):
                    if (iii+1) in s[ii]:
                        # TODO: toi uu sau
                        count += 1
            if (count % 2 != p[ii]):
                # xu ly du lieu
                ok = False
                break
        # TODO: toi uu sau
        if ok:
            ans += 1

    # cap nhat bien
    print(ans)



# cap nhat bien
if __name__ == '__main__':
    main()


