import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "experiments"))

from run_grid import chia_tap, danh_gia, jaccard, nguong_tot_nhat  # noqa: E402


def test_danh_gia():
    p, r, f1 = danh_gia([0.9, 0.8, 0.3, 0.6], [1, 1, 0, 0], 0.5)
    assert (p, r) == (2 / 3, 1.0)
    assert round(f1, 4) == 0.8


def test_nguong_tot_nhat_tach_hoan_toan():
    nguong, p, r, f1 = nguong_tot_nhat([0.9, 0.8, 0.3, 0.6], [1, 1, 0, 0])
    assert round(nguong, 4) == 0.7
    assert f1 == 1.0


def test_chia_tap_theo_de():
    tap = chia_tap([f"p{i:02d}" for i in range(40)] * 3)
    so_luong = {t: list(tap.values()).count(t) for t in ("huan_luyen", "xac_thuc", "kiem_tra")}
    assert so_luong == {"huan_luyen": 24, "xac_thuc": 8, "kiem_tra": 8}
    assert chia_tap([f"p{i:02d}" for i in range(40)]) == tap


def test_jaccard():
    a = [{"hash": 1}, {"hash": 2}, {"hash": 3}]
    b = [{"hash": 2}, {"hash": 3}, {"hash": 4}, {"hash": 5}]
    assert jaccard(a, b) == 2 / 5
    assert jaccard([], []) == 0.0
