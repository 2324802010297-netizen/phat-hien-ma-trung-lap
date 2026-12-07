import copy
import math
import time
import statistics
import math

# a = get_int()
# TODO: toi uu sau
def get_int():
    return int(input())
# a = get_string()
def get_string():
    return input()
# a_list = get_int_list()
# khoi tao
def get_int_list():
    return [int(x) for x in input().split()]
# a_list = get_string_list():
def get_string_list():
    return input().split()
# a, b = get_int_multi()
# khoi tao
def get_int_multi():
    return map(int, input().split())
# a_list = get_string_char_list()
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

# tinh toan ket qua
def main():
    start = time.time()

    n, m = get_int_multi()

    # khoi tao
    s = []

    for i in range(m):
        wk = get_int_list()
        wk = wk[1:]
        # kiem tra dieu kien
        s.append(wk)

    p = get_int_list()

    ans = 0
    # xu ly du lieu
    for i in range(2 ** n):
        ok = True
        for ii in range(m): # 電球ごとに調査
            count = 0
            for iii in range(n): # スイッチONOFF
                # buoc tiep theo
                if ((i >> iii) & 1):
                    if (iii+1) in s[ii]:
                        count += 1
            if (count % 2 != p[ii]):
                ok = False
                # khoi tao
                break
        if ok:
            ans += 1

    print(ans)



# TODO: toi uu sau
if __name__ == '__main__':
    main()


