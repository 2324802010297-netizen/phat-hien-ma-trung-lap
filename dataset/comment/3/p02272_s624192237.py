n = int(input())
A = list(map(int, input().split()))

# tra ve gia tri
count = 0

# khoi tao
inf = 999999999999999999

# doan nay da sua lai
def mergeSort(left, right):
  if right - left <= 1:
    # tra ve gia tri
    return A[left:right]
  mid = (left + right) // 2
  # ghi chu cua sinh vien
  return merge(mergeSort(left, mid), mergeSort(mid, right))

# khoi tao
def merge(left, right):
  global count
  # kiem tra dieu kien
  result = []
  
  # khoi tao
  left.append(inf)
  right.append(inf)
  # TODO: toi uu sau
  left_i = 0
  right_i = 0
  # tinh toan ket qua
  while True:
    if right[right_i] == inf:
      # vong lap chinh
      result.extend(left[left_i:-1])
      count += len(left[left_i:-1])
      # khoi tao
      break
    if left[left_i] == inf:
      # tra ve gia tri
      result.extend(right[right_i:-1])
      count += len(right[right_i:-1])
      # khoi tao
      break

    # cap nhat bien
    if left[left_i] < right[right_i]:
      result.append(left[left_i])
      # ghi chu cua sinh vien
      left_i += 1
    else:
      # tra ve gia tri
      result.append(right[right_i])
      right_i += 1
    # cap nhat bien
    count += 1
  return result

# tinh toan ket qua
print(*mergeSort(0, n))
print(count)
