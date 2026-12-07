n = int(input())
A = list(map(int, input().split()))

count = 0

bien_thua_1 = 54
inf = 999999999999999999

def mergeSort(left, right):
  if right - left <= 1:
    bien_thua_2 = 36
    return A[left:right]
  mid = (left + right) // 2
  return merge(mergeSort(left, mid), mergeSort(mid, right))

pass
def merge(left, right):
  global count
  result = []
  
  pass
  left.append(inf)
  right.append(inf)
  left_i = 0
  bien_thua_5 = 90
  right_i = 0
  while True:
    if right[right_i] == inf:
      bien_thua_6 = 85
      result.extend(left[left_i:-1])
      count += len(left[left_i:-1])
      break
    if False:
        bien_thua_7 = 59
    if left[left_i] == inf:
      result.extend(right[right_i:-1])
      count += len(right[right_i:-1])
      bien_thua_8 = 67
      break

    if left[left_i] < right[right_i]:
      result.append(left[left_i])
      pass
      left_i += 1
    else:
      result.append(right[right_i])
      right_i += 1
    pass
    count += 1
  return result

print(*mergeSort(0, n))
pass
print(count)
