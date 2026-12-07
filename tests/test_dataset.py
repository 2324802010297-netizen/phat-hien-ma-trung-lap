import csv
import os
import random
import py_compile

from experiments.chon_du_lieu import hop_le
from experiments.tao_bien_doi import KIEU, MUC, chen_chu_thich, chen_lenh_thua, dao_thu_tu_ham, doi_ten
from core.normalizer import normalize
from core.tokenizer import tokenize

DATASET = os.path.join(os.path.dirname(os.path.dirname(__file__)), "dataset")
MAU = ("def f(a):\n    s = 0\n    for x in a:\n        s += x\n    return s\n\n\n"
       "def g(b):\n    return f(b) * 2\n\n\ndef h(c):\n    return c + 1\n\n\n"
       "def k(d):\n    return d - 1\n\n\nprint(g([1, 2]), h(3), k(4))\n")


def chuoi_chuan_hoa(source):
    return [t["text"] for t in normalize(tokenize(source))]


def doc_csv(ten):
    with open(os.path.join(DATASET, ten), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_doi_ten_moi_muc_giu_nguyen_chuoi_chuan_hoa():
    for ti_le in (0.3, 0.6, 1.0):
        moi = doi_ten(MAU, random.Random(1), ti_le)
        assert moi != MAU
        assert chuoi_chuan_hoa(moi) == chuoi_chuan_hoa(MAU)


def test_doi_ten_ti_le_thap_doi_it_ten_hon():
    it = doi_ten(MAU, random.Random(1), 0.3)
    het = doi_ten(MAU, random.Random(1), 1.0)
    assert sum(ten in it for ten in ("def f", "def g", "def h", "def k")) > 0
    assert sum(ten in het for ten in ("def f", "def g", "def h", "def k")) == 0


def test_dao_thu_tu_ham_luon_doi_cho():
    for ti_le in (0.2, 0.5, 1.0):
        moi = dao_thu_tu_ham(MAU, random.Random(3), ti_le)
        assert moi != MAU
        assert sorted(moi.split("\n")) == sorted(MAU.split("\n"))


def test_chu_thich_va_lenh_thua_theo_muc(tmp_path):
    so_chu_thich = [chen_chu_thich(MAU, random.Random(1), n).count("#") for n in (10, 5, 2)]
    assert so_chu_thich[0] < so_chu_thich[1] < so_chu_thich[2]
    so_dong = [len(chen_lenh_thua(MAU, random.Random(1), n).split("\n")) for n in (10, 5, 3)]
    assert so_dong[0] <= so_dong[1] <= so_dong[2]
    p = tmp_path / "a.py"
    p.write_text(chen_lenh_thua("def f():\n\tx = 1\n\treturn x\n", random.Random(1), 1), encoding="utf-8")
    py_compile.compile(str(p), doraise=True)


def test_tieu_chi_chon():
    assert hop_le(MAU + "x = 1\n" * 12)
    assert not hop_le(MAU)
    assert not hop_le("x = 1\n" * 40)


def test_nguon_du_lieu():
    rows = doc_csv("nguon_du_lieu.csv")
    assert len(rows) == 120
    theo_de = {}
    for r in rows:
        assert r["ten_file"] == f"{r['ma_de']}_{r['ma_bai_nop']}.py"
        assert r["duong_dan_goc_trong_codenet"].endswith(f"/{r['ma_de']}/{r['ma_bai_nop']}.py")
        theo_de.setdefault(r["ma_de"], []).append(r["ten_file"])
    assert len(theo_de) == 40
    assert all(len(v) == 3 for v in theo_de.values())


def test_du_lieu_day_du():
    rows = doc_csv("nguon_du_lieu.csv")
    for r in rows:
        py_compile.compile(os.path.join(DATASET, "original", r["ten_file"]), doraise=True)
    cap = doc_csv("pairs.csv")
    for c in cap:
        assert os.path.exists(os.path.join(os.path.dirname(DATASET), c["file_b"]))
    duong = [c for c in cap if c["nhan"] == "1"]
    assert len(duong) == 480
    for kieu in KIEU:
        for muc in MUC[kieu]:
            assert sum(c["kieu"] == kieu and c["muc"] == muc for c in duong) == 40
    assert sum(c["kieu"] == "cung_de" for c in cap) == 120
    assert sum(c["kieu"] == "khac_de" for c in cap) == 360
    for c in cap:
        de_a = os.path.basename(c["file_a"]).split("_")[0]
        de_b = os.path.basename(c["file_b"]).split("_")[0]
        assert c["nhom_goc"] == de_a
        assert (de_a == de_b) == (c["kieu"] != "khac_de")
    assert len({(c["file_a"], c["file_b"]) for c in cap}) == len(cap)
