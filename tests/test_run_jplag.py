import json
import os
import sys
import zipfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "experiments"))

from run_jplag import doc_ket_qua_zip, ten_phang, tong_hop  # noqa: E402


def test_ten_phang():
    assert ten_phang("dataset/rename/bai01.py") == "rename__bai01.py"


def test_doc_ket_qua_zip(tmp_path):
    duong_dan = tmp_path / "ket_qua.zip"
    with zipfile.ZipFile(duong_dan, "w") as z:
        z.writestr("overview.json", "{}")
        z.writestr("a.py-b.py.json", json.dumps({"id1": "a.py", "id2": "b.py", "similarity": 0.75}))
        z.writestr("files\\a.py\\a.py.json", "{}")
    diem = doc_ket_qua_zip(duong_dan)
    assert diem == {frozenset(("a.py", "b.py")): 0.75}


def test_tong_hop():
    kieu = ["rename", "reorder", "comment", "deadcode", "khac"]
    cap = [{"kieu": k, "nhan": "0" if k == "khac" else "1"} for k in kieu]
    dong = tong_hop("jplag", cap, [1.0, 0.8, 1.0, 0.7, 0.1])
    assert dong["f1"] == 1.0
    assert dong["khoang_cach"] == 0.6
    assert dong["diem_tb_reorder"] == 0.8
