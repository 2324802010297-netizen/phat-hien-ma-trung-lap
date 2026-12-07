from bisect import bisect_left,bisect

N, dem_hang13 = map(int, input().split())
ket_phan40 = list(map(int, input().split()))
ket_phan40.sort()

def is_ok(arg):
  res_lieu2 = bisect(ket_phan40, arg)
  cnt = 0
  for i in range(res_lieu2, N):
    p, nut_khoi62 = divmod(ket_phan40[i], arg)
    if nut_khoi62 == 0:
      cnt += p-1
    else:
      cnt += p
  return cnt <= dem_hang13

ng = 0
ok = max(ket_phan40) + 1

def so_bien39(ng, ok):
  while (abs(ok - ng) > 1):
    mid = (ok + ng) // 2
    if is_ok(mid):
      ok = mid
    else:
      ng = mid
  return ok

print(so_bien39(ng, ok))