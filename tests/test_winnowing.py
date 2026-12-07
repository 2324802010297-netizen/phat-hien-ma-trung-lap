from core.compare import matched_regions, similarity
from core.winnowing import fingerprint, hash_kgram, kgrams, winnow

CODE_A = '''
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

CODE_A_DOI_TEN = '''
def sum_all(items):
    # cong don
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

CODE_KHAC = '''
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


def test_kgrams_tinh_tay_k3():
    tokens = [
        {"text": "V", "line": 1},
        {"text": "=", "line": 1},
        {"text": "C", "line": 1},
        {"text": "V", "line": 2},
        {"text": "=", "line": 2},
    ]
    grams = kgrams(tokens, 3)
    assert [g["text"] for g in grams] == ["V = C", "= C V", "C V ="]
    assert [(g["start_line"], g["end_line"]) for g in grams] == [(1, 1), (1, 2), (1, 2)]


def test_winnow_tinh_tay_w4():
    hashes = [5, 3, 8, 3, 9, 2, 7]
    assert winnow(hashes, 4) == [(3, 3), (5, 2)]


def test_winnow_it_hon_w():
    assert winnow([4, 1, 1], 4) == [(2, 1)]
    assert winnow([], 4) == []


def test_hash_kgram_md5_8_byte():
    h = hash_kgram("V = C")
    assert 0 <= h < 2 ** 64
    assert h == hash_kgram("V = C")


def test_hai_bai_giong_het():
    fp = fingerprint(CODE_A, 3, 4)
    assert similarity(fp, fingerprint(CODE_A, 3, 4)) == 1.0


def test_doi_ten_va_chu_thich_van_la_1():
    assert similarity(fingerprint(CODE_A, 3, 4), fingerprint(CODE_A_DOI_TEN, 3, 4)) == 1.0


def test_hai_bai_khac_han():
    value = similarity(fingerprint(CODE_A, 5, 4), fingerprint(CODE_KHAC, 5, 4))
    assert value < 0.3


def test_chay_hai_lan_cung_ket_qua():
    assert fingerprint(CODE_A, 3, 4) == fingerprint(CODE_A, 3, 4)


def test_ma_ngan_hon_k():
    assert fingerprint("x = 1", 5, 4) == []


def test_matched_regions():
    regions = matched_regions(fingerprint(CODE_A, 3, 4), fingerprint(CODE_A_DOI_TEN, 3, 4))
    assert regions["a"] and regions["b"]
    assert regions["a"][0][0] == 2
    assert regions["b"][0][0] == 2
