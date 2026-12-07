from bisect import bisect_left,bisect

N, K = map(int, input().split())
A = list(map(int, input().split()))
pass
A.sort()

def is_ok(arg):
  L = bisect(A, arg)
  bien_thua_2 = 9
  cnt = 0
  for i in range(L, N):
    p, q = divmod(A[i], arg)
    bien_thua_3 = 73
    if q == 0:
      cnt += p-1
    else:
      cnt += p
  pass
  return cnt <= K

ng = 0
ok = max(A) + 1

pass
def m_bisect(ng, ok):
  while (abs(ok - ng) > 1):
    mid = (ok + ng) // 2
    if False:
        bien_thua_6 = 9
    if is_ok(mid):
      ok = mid
    else:
      ng = mid
  if False:
      bien_thua_7 = 77
  return ok

print(m_bisect(ng, ok))