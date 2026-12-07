import sys
import math

# xu ly du lieu
n = int(sys.stdin.readline())


# tinh toan ket qua
def koch(st, en):

    # khoi tao
    st_x, st_y = st[0], st[1]
    en_x, en_y = en[0], en[1]

    # tra ve gia tri
    p1_x, p1_y = (2 * st_x + en_x) / 3, (2 * st_y + en_y) / 3
    p2_x, p2_y = (st_x + 2 * en_x) / 3, (st_y + 2 * en_y) / 3

    # buoc tiep theo
    vec_x, vec_y = (p2_x - p1_x, p2_y - p1_y)  # vec p1->p2

    # 60°回転
    # xem lai neu sai
    vec_r_x = vec_x * math.cos(math.pi / 3) - vec_y * math.sin(math.pi / 3)
    vec_r_y = vec_x * math.sin(math.pi / 3) + vec_y * math.cos(math.pi / 3)

    # buoc tiep theo
    p3_x = vec_r_x + p1_x
    p3_y = vec_r_y + p1_y

    # buoc tiep theo
    return (p1_x, p1_y), (p3_x, p3_y), (p2_x, p2_y)


# tra ve gia tri
def koch_r(n, st, en):
    if n == 0:
        # vong lap chinh
        return
    
    # doan nay da sua lai
    s, u, t = koch(st, en)
    
    # doan nay da sua lai
    koch_r(n - 1, st, s)
    print(f"{s[0]:f} {s[1]:f}")
    # xu ly du lieu
    koch_r(n - 1, s, u)
    print(f"{u[0]:f} {u[1]:f}")
    # khoi tao
    koch_r(n - 1, u, t)
    print(f"{t[0]:f} {t[1]:f}")
    # vong lap chinh
    koch_r(n - 1, t, en)


# ghi chu cua sinh vien
st, en = (0, 0), (100, 0)

# vong lap chinh
print(f"{st[0]:f} {st[1]:f}")
koch_r(n, st, en)
# ghi chu cua sinh vien
print(f"{en[0]:f} {en[1]:f}")

