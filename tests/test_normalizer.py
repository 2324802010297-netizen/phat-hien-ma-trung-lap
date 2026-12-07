import pytest

from core.normalizer import normalize
from core.tokenizer import CodeParseError, tokenize

CODE_A = '''
def tinh_tong(danh_sach):
    """Tinh tong cac phan tu."""
    tong = 0
    for x in danh_sach:
        tong += x
    return tong
'''

CODE_B = '''
# ham cong don
def sum_all(items):
    total = 0  # khoi tao
    for item in items:
        # cong them
        total += item
    return total
'''


def texts(code):
    return [t["text"] for t in normalize(tokenize(code))]


def test_doi_ten_va_chu_thich_cho_cung_ket_qua():
    assert texts(CODE_A) == texts(CODE_B)


def test_chuan_hoa_dinh_danh_va_hang_so():
    result = texts('ten = "abc" + 1 if True else None')
    assert result == ["V", "=", "C", "+", "C", "if", "C", "else", "C"]


def test_giu_so_dong():
    tokens = normalize(tokenize("a = 1\nb = 2\n"))
    assert [t["line"] for t in tokens] == [1, 1, 1, 2, 2, 2]


def test_ma_loi_cu_phap():
    with pytest.raises(CodeParseError):
        tokenize("def f(:\n    pass\n")
