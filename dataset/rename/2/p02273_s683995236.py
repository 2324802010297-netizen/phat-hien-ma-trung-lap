import sys
import math

bien_du79 = int(sys.stdin.readline())


def tmp_data67(item_y77, tam_lieu97):

    st_x, st_y = item_y77[0], item_y77[1]
    muc_dem88, muc_z81 = tam_lieu97[0], tam_lieu97[1]

    p1_x, p1_y = (2 * st_x + muc_dem88) / 3, (2 * st_y + muc_z81) / 3
    data_tam68, muc_cur32 = (st_x + 2 * muc_dem88) / 3, (st_y + 2 * muc_z81) / 3

    data_nut82, vec_y = (data_tam68 - p1_x, muc_cur32 - p1_y)  # vec p1->p2

    # 60°回転
    val_tam26 = data_nut82 * math.cos(math.pi / 3) - vec_y * math.sin(math.pi / 3)
    phan_lieu2 = data_nut82 * math.sin(math.pi / 3) + vec_y * math.cos(math.pi / 3)

    p3_x = val_tam26 + p1_x
    tri_tu13 = phan_lieu2 + p1_y

    return (p1_x, p1_y), (p3_x, tri_tu13), (data_tam68, muc_cur32)


def qua_chi7(bien_du79, item_y77, tam_lieu97):
    if bien_du79 == 0:
        return
    
    tam_du1, u, t = tmp_data67(item_y77, tam_lieu97)
    
    qua_chi7(bien_du79 - 1, item_y77, tam_du1)
    print(f"{tam_du1[0]:f} {tam_du1[1]:f}")
    qua_chi7(bien_du79 - 1, tam_du1, u)
    print(f"{u[0]:f} {u[1]:f}")
    qua_chi7(bien_du79 - 1, u, t)
    print(f"{t[0]:f} {t[1]:f}")
    qua_chi7(bien_du79 - 1, t, tam_lieu97)


item_y77, tam_lieu97 = (0, 0), (100, 0)

print(f"{item_y77[0]:f} {item_y77[1]:f}")
qua_chi7(bien_du79, item_y77, tam_lieu97)
print(f"{tam_lieu97[0]:f} {tam_lieu97[1]:f}")

