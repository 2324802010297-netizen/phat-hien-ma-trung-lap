res_hang25 = int(input())
du_dem99 = list(map(int, input().split()))

val_qua86 = 0

inf = 999999999999999999

def qua_tri82(left, right):
  if right - left <= 1:
    return du_dem99[left:right]
  tu_dem92 = (left + right) // 2
  return bien_muc79(qua_tri82(left, tu_dem92), qua_tri82(tu_dem92, right))

def bien_muc79(left, right):
  global val_qua86
  so_val75 = []
  
  left.append(inf)
  right.append(inf)
  left_i = 0
  res_data56 = 0
  while True:
    if right[res_data56] == inf:
      so_val75.extend(left[left_i:-1])
      val_qua86 += len(left[left_i:-1])
      break
    if left[left_i] == inf:
      so_val75.extend(right[res_data56:-1])
      val_qua86 += len(right[res_data56:-1])
      break

    if left[left_i] < right[res_data56]:
      so_val75.append(left[left_i])
      left_i += 1
    else:
      so_val75.append(right[res_data56])
      res_data56 += 1
    val_qua86 += 1
  return so_val75

print(*qua_tri82(0, res_hang25))
print(val_qua86)
