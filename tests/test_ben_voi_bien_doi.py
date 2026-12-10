from core.compare import similarity
from core.normalizer import normalize
from core.tokenizer import tokenize
from core.winnowing import fingerprint

K = 7
W = 10
THRESHOLD = 0.5556

BAI_GOC = '''
def tinh_tong(danh_sach):
    tong = 0
    for x in danh_sach:
        tong += x
    return tong


def tim_max(a):
    m = a[0]
    for v in a:
        if v > m:
            m = v
    return m
'''

BAI_DOI_TEN = '''
def sum_all(items):
    total = 0
    for item in items:
        total += item
    return total


def find_max(arr):
    best = arr[0]
    for value in arr:
        if value > best:
            best = value
    return best
'''

BAI_CO_CHU_THICH = '''
# tinh tong
def tinh_tong(danh_sach):
    """Tinh tong cac phan tu."""
    tong = 0  # khoi tao
    for x in danh_sach:
        # cong don
        tong += x
    return tong


def tim_max(a):
    """Tim phan tu lon nhat."""
    m = a[0]
    for v in a:
        if v > m:
            m = v
    return m
'''

BAI_KHAC = '''
class Stack:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)

    def pop(self):
        return self.data.pop()

    def empty(self):
        return len(self.data) == 0
'''


def texts(code):
    return [t["text"] for t in normalize(tokenize(code))]


def test_doi_ten_bien_cung_chuoi_token():
    assert texts(BAI_GOC) == texts(BAI_DOI_TEN)


def test_chu_thich_va_docstring_khong_doi_token():
    assert texts(BAI_GOC) == texts(BAI_CO_CHU_THICH)


def test_bai_doi_ten_toan_bo_bien_diem_bang_1():
    fp_goc = fingerprint(BAI_GOC, K, W)
    fp_doi = fingerprint(BAI_DOI_TEN, K, W)
    assert fp_goc
    assert similarity(fp_goc, fp_doi) == 1.0


def test_hai_bai_khac_han_duoi_nguong():
    fp_goc = fingerprint(BAI_GOC, K, W)
    fp_khac = fingerprint(BAI_KHAC, K, W)
    assert similarity(fp_goc, fp_khac) < THRESHOLD