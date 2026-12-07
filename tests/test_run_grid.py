import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "experiments"))

from run_grid import danh_gia, nguong_tot_nhat  # noqa: E402


def test_danh_gia():
    p, r, f1 = danh_gia([0.9, 0.8, 0.3, 0.6], [1, 1, 0, 0], 0.5)
    assert (p, r) == (2 / 3, 1.0)
    assert round(f1, 4) == 0.8


def test_nguong_tot_nhat_tach_hoan_toan():
    nguong, p, r, f1 = nguong_tot_nhat([0.9, 0.8, 0.3, 0.6], [1, 1, 0, 0])
    assert nguong == 0.8
    assert f1 == 1.0
