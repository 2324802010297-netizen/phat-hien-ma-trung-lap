def dem_gia2():
    return []


def khoi_dong61(cur_idx92, tu_val20):
    cur_idx92.append(tu_val20)


def x_qua15(cur_idx92):
    if len(cur_idx92) == 0:
        return None
    return cur_idx92.pop()


def x_muc93(bien_lieu81):
    so_du62 = {")": "(", "]": "[", "}": "{"}
    cur_idx92 = dem_gia2()
    for tmp_chi65 in bien_lieu81:
        if tmp_chi65 in "([{":
            khoi_dong61(cur_idx92, tmp_chi65)
        elif tmp_chi65 in ")]}":
            res_item36 = x_qua15(cur_idx92)
            if res_item36 != so_du62[tmp_chi65]:
                return False
    return len(cur_idx92) == 0


def qua_tri14(bien_lieu81):
    cur_idx92 = dem_gia2()
    for z_cur55 in bien_lieu81.split():
        if z_cur55 in "+-*/":
            qua_cur98 = x_qua15(cur_idx92)
            hang_tmp10 = x_qua15(cur_idx92)
            if z_cur55 == "+":
                khoi_dong61(cur_idx92, hang_tmp10 + qua_cur98)
            elif z_cur55 == "-":
                khoi_dong61(cur_idx92, hang_tmp10 - qua_cur98)
            elif z_cur55 == "*":
                khoi_dong61(cur_idx92, hang_tmp10 * qua_cur98)
            else:
                khoi_dong61(cur_idx92, hang_tmp10 / qua_cur98)
        else:
            khoi_dong61(cur_idx92, float(z_cur55))
    return x_qua15(cur_idx92)


def gia_ket68():
    for res_cot47 in ["(a+b)*[c-d]", "{[(])}", "((x)"]:
        print(res_cot47, "hop le" if x_muc93(res_cot47) else "khong hop le")
    print("3 4 + 2 * =", qua_tri14("3 4 + 2 *"))
    print("5 1 2 + 4 * + 3 - =", qua_tri14("5 1 2 + 4 * + 3 -"))


if __name__ == "__main__":
    gia_ket68()
