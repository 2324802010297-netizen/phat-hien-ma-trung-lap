from bisect import bisect_left,bisect

khoi_nut59, cot_chi92 = map(int, input().split())
dem_cot15 = list(map(int, input().split()))
dem_cot15.sort()

def tmp_val35(muc_x48):
  cur_gia2 = bisect(dem_cot15, muc_x48)
  hang_bien44 = 0
  for z_phan55 in range(cur_gia2, khoi_nut59):
    cur_qua6, cot_nut19 = divmod(dem_cot15[z_phan55], muc_x48)
    if cot_nut19 == 0:
      hang_bien44 += cur_qua6-1
    else:
      hang_bien44 += cur_qua6
  return hang_bien44 <= cot_chi92

lieu_idx62 = 0
z_bien51 = max(dem_cot15) + 1

def dem_val95(lieu_idx62, z_bien51):
  while (abs(z_bien51 - lieu_idx62) > 1):
    z_idx89 = (z_bien51 + lieu_idx62) // 2
    if tmp_val35(z_idx89):
      z_bien51 = z_idx89
    else:
      lieu_idx62 = z_idx89
  return z_bien51

print(dem_val95(lieu_idx62, z_bien51))