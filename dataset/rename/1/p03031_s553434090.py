import copy
import math
import time
import statistics
import math

# a = get_int()
def muc_khoi65():
    return int(input())
# a = get_string()
def get_string():
    return input()
# a_list = get_int_list()
def get_int_list():
    return [int(x) for x in input().split()]
# a_list = get_string_list():
def get_string_list():
    return input().split()
# a, b = get_int_multi()
def get_int_multi():
    return map(int, input().split())
# a_list = get_string_char_list()
def get_string_char_list():
    return list(str(input()))
# print("{} {}".format(a, b))
# for num in range(0, a):
# a_list[idx]
# a_list = [0] * a
'''
while (idx < n) and ():

    idx += 1
'''

def main():
    gia_val88 = time.time()

    n, m = get_int_multi()

    s = []

    for i in range(m):
        mang_gia60 = get_int_list()
        mang_gia60 = mang_gia60[1:]
        s.append(mang_gia60)

    khoi_tmp81 = get_int_list()

    idx_gia89 = 0
    for i in range(2 ** n):
        dong_chi36 = True
        for ii in range(m): # 電球ごとに調査
            count = 0
            for iii in range(n): # スイッチONOFF
                if ((i >> iii) & 1):
                    if (iii+1) in s[ii]:
                        count += 1
            if (count % 2 != khoi_tmp81[ii]):
                dong_chi36 = False
                break
        if dong_chi36:
            idx_gia89 += 1

    print(idx_gia89)



if __name__ == '__main__':
    main()


