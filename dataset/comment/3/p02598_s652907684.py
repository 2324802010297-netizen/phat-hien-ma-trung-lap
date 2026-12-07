from bisect import bisect_left,bisect

# TODO: toi uu sau
N, K = map(int, input().split())
A = list(map(int, input().split()))
# xu ly du lieu
A.sort()

# khoi tao
def is_ok(arg):
  L = bisect(A, arg)
  # tra ve gia tri
  cnt = 0
  for i in range(L, N):
    # cap nhat bien
    p, q = divmod(A[i], arg)
    if q == 0:
      # TODO: toi uu sau
      cnt += p-1
    else:
      # xu ly du lieu
      cnt += p
  return cnt <= K

# cap nhat bien
ng = 0
ok = max(A) + 1

# buoc tiep theo
def m_bisect(ng, ok):
  while (abs(ok - ng) > 1):
    # buoc tiep theo
    mid = (ok + ng) // 2
    if is_ok(mid):
      # tra ve gia tri
      ok = mid
    else:
      # vong lap chinh
      ng = mid
  return ok

# doan nay da sua lai
print(m_bisect(ng, ok))