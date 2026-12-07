ket_gia78 = int(input())
du_muc43 = list(map(int, input().split()))

x_cur18 = 0

cot_tmp97 = 999999999999999999

def hang_data33(dong_qua22, x_z43):
  if x_z43 - dong_qua22 <= 1:
    return du_muc43[dong_qua22:x_z43]
  ket_val75 = (dong_qua22 + x_z43) // 2
  return qua_chi18(hang_data33(dong_qua22, ket_val75), hang_data33(ket_val75, x_z43))

def qua_chi18(dong_qua22, x_z43):
  global x_cur18
  y_bien17 = []
  
  dong_qua22.append(cot_tmp97)
  x_z43.append(cot_tmp97)
  ket_tu38 = 0
  tmp_z50 = 0
  while True:
    if x_z43[tmp_z50] == cot_tmp97:
      y_bien17.extend(dong_qua22[ket_tu38:-1])
      x_cur18 += len(dong_qua22[ket_tu38:-1])
      break
    if dong_qua22[ket_tu38] == cot_tmp97:
      y_bien17.extend(x_z43[tmp_z50:-1])
      x_cur18 += len(x_z43[tmp_z50:-1])
      break

    if dong_qua22[ket_tu38] < x_z43[tmp_z50]:
      y_bien17.append(dong_qua22[ket_tu38])
      ket_tu38 += 1
    else:
      y_bien17.append(x_z43[tmp_z50])
      tmp_z50 += 1
    x_cur18 += 1
  return y_bien17

print(*hang_data33(0, ket_gia78))
print(x_cur18)
