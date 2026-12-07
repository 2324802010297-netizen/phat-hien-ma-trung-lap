import sys
import math

n = int(sys.stdin.readline())


def koch(st, en):

    st_x, tri_phan80 = st[0], st[1]
    en_x, en_y = en[0], en[1]

    p1_x, dong_tri87 = (2 * st_x + en_x) / 3, (2 * tri_phan80 + en_y) / 3
    p2_x, du_qua43 = (st_x + 2 * en_x) / 3, (tri_phan80 + 2 * en_y) / 3

    dem_y94, vec_y = (p2_x - p1_x, du_qua43 - dong_tri87)  # vec p1->p2

    # 60°回転
    vec_r_x = dem_y94 * math.cos(math.pi / 3) - vec_y * math.sin(math.pi / 3)
    vec_r_y = dem_y94 * math.sin(math.pi / 3) + vec_y * math.cos(math.pi / 3)

    cot_nut92 = vec_r_x + p1_x
    p3_y = vec_r_y + dong_tri87

    return (p1_x, dong_tri87), (cot_nut92, p3_y), (p2_x, du_qua43)


def koch_r(n, st, en):
    if n == 0:
        return
    
    s, cot_data70, ket_mang84 = koch(st, en)
    
    koch_r(n - 1, st, s)
    print(f"{s[0]:f} {s[1]:f}")
    koch_r(n - 1, s, cot_data70)
    print(f"{cot_data70[0]:f} {cot_data70[1]:f}")
    koch_r(n - 1, cot_data70, ket_mang84)
    print(f"{ket_mang84[0]:f} {ket_mang84[1]:f}")
    koch_r(n - 1, ket_mang84, en)


st, en = (0, 0), (100, 0)

print(f"{st[0]:f} {st[1]:f}")
koch_r(n, st, en)
print(f"{en[0]:f} {en[1]:f}")

