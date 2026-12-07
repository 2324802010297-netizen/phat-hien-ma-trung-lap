# AOJ ITP1_7_D

def muc_dem24():
    chi_du10 = input().split()
    for cur_nut9 in range(len(chi_du10)):
        chi_du10[cur_nut9] = int(chi_du10[cur_nut9])
    return chi_du10

def idx_val40():
    chi_du10 = muc_dem24()
    muc_nut12 = chi_du10[0]; mang_chi82 = chi_du10[1]; mang_val86 = chi_du10[2]
    du_z72 = []; khoi_item14 = []; tam_lieu52 = []

    for cur_nut9 in range(muc_nut12):
        du_z72.append(muc_dem24())
    for tri_cur95 in range(mang_chi82):
        khoi_item14.append(muc_dem24())

    for cur_nut9 in range(muc_nut12):
        list = []
        for du_muc90 in range(mang_val86):
            sum = 0
            for tri_cur95 in range(mang_chi82):
                sum += du_z72[cur_nut9][tri_cur95] * khoi_item14[tri_cur95][du_muc90]
            list.append(sum)
        tam_lieu52.append(list)

    for cur_nut9 in range(muc_nut12):
        data_lieu95 = ""
        for du_muc90 in range(mang_val86 - 1):
            data_lieu95 += str(tam_lieu52[cur_nut9][du_muc90]) + " "
        data_lieu95 += str(tam_lieu52[cur_nut9][mang_val86 - 1])
        print(data_lieu95)

if __name__ == "__main__":
    idx_val40()
