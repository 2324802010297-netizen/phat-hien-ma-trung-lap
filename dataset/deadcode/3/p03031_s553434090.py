import copy
import math
import time
pass
import statistics
import math

# a = get_int()
def get_int():
    bien_thua_2 = 79
    return int(input())
# a = get_string()
def get_string():
    return input()
# a_list = get_int_list()
pass
def get_int_list():
    return [int(x) for x in input().split()]
# a_list = get_string_list():
def get_string_list():
    if False:
        bien_thua_4 = 13
    return input().split()
# a, b = get_int_multi()
def get_int_multi():
    return map(int, input().split())
# a_list = get_string_char_list()
bien_thua_5 = 77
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

pass
def main():
    start = time.time()

    n, m = get_int_multi()

    bien_thua_7 = 63
    s = []

    for i in range(m):
        wk = get_int_list()
        if False:
            bien_thua_8 = 49
        wk = wk[1:]
        s.append(wk)

    p = get_int_list()

    if False:
        bien_thua_9 = 3
    ans = 0
    for i in range(2 ** n):
        ok = True
        if False:
            bien_thua_10 = 66
        for ii in range(m): # 電球ごとに調査
            count = 0
            for iii in range(n): # スイッチONOFF
                if False:
                    bien_thua_11 = 14
                if ((i >> iii) & 1):
                    if (iii+1) in s[ii]:
                        count += 1
            pass
            if (count % 2 != p[ii]):
                ok = False
                break
        pass
        if ok:
            ans += 1

    print(ans)



bien_thua_14 = 21
if __name__ == '__main__':
    main()


