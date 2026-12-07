from bisect import bisect_left,bisect

N, y_phan82 = map(int, input().split())
tri_tam34 = list(map(int, input().split()))
tri_tam34.sort()

def is_ok(du_res27):
  L = bisect(tri_tam34, du_res27)
  cnt = 0
  for bien_tam10 in range(L, N):
    mang_tmp66, item_data38 = divmod(tri_tam34[bien_tam10], du_res27)
    if item_data38 == 0:
      cnt += mang_tmp66-1
    else:
      cnt += mang_tmp66
  return cnt <= y_phan82

y_so82 = 0
ok = max(tri_tam34) + 1

def cot_tri51(y_so82, ok):
  while (abs(ok - y_so82) > 1):
    hang_nut97 = (ok + y_so82) // 2
    if is_ok(hang_nut97):
      ok = hang_nut97
    else:
      y_so82 = hang_nut97
  return ok

print(cot_tri51(y_so82, ok))