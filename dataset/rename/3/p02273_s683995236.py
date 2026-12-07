import sys
import math

data_dong66 = int(sys.stdin.readline())


def res_item36(tmp_chi65, qua_tri14):

    du_tu30, x_qua15 = tmp_chi65[0], tmp_chi65[1]
    qua_val10, cot_tu14 = qua_tri14[0], qua_tri14[1]

    qua_idx46, z_cur55 = (2 * du_tu30 + qua_val10) / 3, (2 * x_qua15 + cot_tu14) / 3
    ket_cur67, val_cot56 = (du_tu30 + 2 * qua_val10) / 3, (x_qua15 + 2 * cot_tu14) / 3

    dem_gia2, phan_tmp6 = (ket_cur67 - qua_idx46, val_cot56 - z_cur55)  # vec p1->p2

    # 60°回転
    so_hang48 = dem_gia2 * math.cos(math.pi / 3) - phan_tmp6 * math.sin(math.pi / 3)
    tam_khoi97 = dem_gia2 * math.sin(math.pi / 3) + phan_tmp6 * math.cos(math.pi / 3)

    lieu_qua2 = so_hang48 + qua_idx46
    tu_val20 = tam_khoi97 + z_cur55

    return (qua_idx46, z_cur55), (lieu_qua2, tu_val20), (ket_cur67, val_cot56)


def khoi_dong61(data_dong66, tmp_chi65, qua_tri14):
    if data_dong66 == 0:
        return
    
    gia_ket68, cur_idx92, x_muc93 = res_item36(tmp_chi65, qua_tri14)
    
    khoi_dong61(data_dong66 - 1, tmp_chi65, gia_ket68)
    print(f"{gia_ket68[0]:f} {gia_ket68[1]:f}")
    khoi_dong61(data_dong66 - 1, gia_ket68, cur_idx92)
    print(f"{cur_idx92[0]:f} {cur_idx92[1]:f}")
    khoi_dong61(data_dong66 - 1, cur_idx92, x_muc93)
    print(f"{x_muc93[0]:f} {x_muc93[1]:f}")
    khoi_dong61(data_dong66 - 1, x_muc93, qua_tri14)


tmp_chi65, qua_tri14 = (0, 0), (100, 0)

print(f"{tmp_chi65[0]:f} {tmp_chi65[1]:f}")
khoi_dong61(data_dong66, tmp_chi65, qua_tri14)
print(f"{qua_tri14[0]:f} {qua_tri14[1]:f}")

