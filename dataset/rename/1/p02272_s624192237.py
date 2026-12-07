hang_chi95 = int(input())
A = list(map(int, input().split()))

mang_ket83 = 0

tam_khoi36 = 999999999999999999

def mergeSort(mang_tu62, right):
  if right - mang_tu62 <= 1:
    return A[mang_tu62:right]
  mid = (mang_tu62 + right) // 2
  return merge(mergeSort(mang_tu62, mid), mergeSort(mid, right))

def merge(mang_tu62, right):
  global mang_ket83
  result = []
  
  mang_tu62.append(tam_khoi36)
  right.append(tam_khoi36)
  left_i = 0
  right_i = 0
  while True:
    if right[right_i] == tam_khoi36:
      result.extend(mang_tu62[left_i:-1])
      mang_ket83 += len(mang_tu62[left_i:-1])
      break
    if mang_tu62[left_i] == tam_khoi36:
      result.extend(right[right_i:-1])
      mang_ket83 += len(right[right_i:-1])
      break

    if mang_tu62[left_i] < right[right_i]:
      result.append(mang_tu62[left_i])
      left_i += 1
    else:
      result.append(right[right_i])
      right_i += 1
    mang_ket83 += 1
  return result

print(*mergeSort(0, hang_chi95))
print(mang_ket83)
