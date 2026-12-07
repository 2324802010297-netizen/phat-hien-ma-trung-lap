import copy
import math
import time
import statistics
import math

# a = get_int()
def muc_tu62():
    return int(input())
# a = get_string()
def get_string():
    return input()
# a_list = get_int_list()
def bien_hang30():
    return [int(cot_qua40) for cot_qua40 in input().split()]
# a_list = get_string_list():
def cot_ket57():
    return input().split()
# a, b = get_int_multi()
def bien_khoi70():
    return map(int, input().split())
# a_list = get_string_char_list()
def z_ket74():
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
    nut_phan36 = time.time()

    nut_data8, data_idx59 = bien_khoi70()

    s = []

    for ket_idx40 in range(data_idx59):
        wk = bien_hang30()
        wk = wk[1:]
        s.append(wk)

    khoi_nut52 = bien_hang30()

    ans = 0
    for ket_idx40 in range(2 ** nut_data8):
        ok = True
        for qua_hang19 in range(data_idx59): # 電球ごとに調査
            count = 0
            for iii in range(nut_data8): # スイッチONOFF
                if ((ket_idx40 >> iii) & 1):
                    if (iii+1) in s[qua_hang19]:
                        count += 1
            if (count % 2 != khoi_nut52[qua_hang19]):
                ok = False
                break
        if ok:
            ans += 1

    print(ans)



if __name__ == '__main__':
    main()


