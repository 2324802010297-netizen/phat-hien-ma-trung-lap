import csv
import os
import random
import py_compile

from experiments.tao_bien_doi import KIEU, chen_lenh_thua, dao_thu_tu_ham, doi_ten
from core.normalizer import normalize
from core.tokenizer import tokenize

DATASET = os.path.join(os.path.dirname(os.path.dirname(__file__)), "dataset")
MAU = "def f(a):\n    s = 0\n    for x in a:\n        s += x\n    return s\n\n\ndef g(b):\n    return f(b) * 2\n"


def chuoi_chuan_hoa(source):
    return [t["text"] for t in normalize(tokenize(source))]


def test_doi_ten_giu_nguyen_chuoi_chuan_hoa():
    moi = doi_ten(MAU, random.Random(1))
    assert moi != MAU
    assert chuoi_chuan_hoa(moi) == chuoi_chuan_hoa(MAU)


def test_dao_thu_tu_ham():
    moi = dao_thu_tu_ham(MAU, random.Random(1))
    assert moi.index("def g") < moi.index("def f")


def test_lenh_thua_bien_dich_duoc(tmp_path):
    p = tmp_path / "a.py"
    p.write_text(chen_lenh_thua(MAU, random.Random(1)), encoding="utf-8")
    py_compile.compile(str(p), doraise=True)


def test_du_lieu_day_du():
    goc = sorted(n for n in os.listdir(os.path.join(DATASET, "original")) if n.endswith(".py"))
    assert len(goc) == 20
    for kieu in ["original"] + KIEU:
        for ten in goc:
            py_compile.compile(os.path.join(DATASET, kieu, ten), doraise=True)
    with open(os.path.join(DATASET, "pairs.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert sum(r["nhan"] == "1" for r in rows) == 80
    assert sum(r["nhan"] == "0" for r in rows) == 80
