import json
import os
import sys
import zipfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "experiments"))

from run_jplag import doc_ket_qua_zip, ten_phang, tong_hop  # noqa: E402


def test_ten_phang():
    assert ten_phang("dataset/rename/1/p02239_s1.py") == "rename__1__p02239_s1.py"
    assert ten_phang("dataset/original/p02239_s1.py") == "original__p02239_s1.py"


def test_doc_ket_qua_zip(tmp_path):
    tong_quan = {"failed_submission_names": [], "metrics": [
        {"name": "AVG", "topComparisons": [{"first_submission": "a.py", "second_submission": "b.py",
                                            "similarity": 0.6}]},
        {"name": "MAX", "topComparisons": [{"first_submission": "a.py", "second_submission": "b.py",
                                            "similarity": 0.75}]}]}
    duong_dan = tmp_path / "ket_qua.zip"
    with zipfile.ZipFile(duong_dan, "w") as z:
        z.writestr("overview.json", json.dumps(tong_quan))
    _, diem = doc_ket_qua_zip(duong_dan)
    assert diem["AVG"] == {frozenset(("a.py", "b.py")): 0.6}
    assert diem["MAX"] == {frozenset(("b.py", "a.py")): 0.75}


def test_tong_hop():
    cap = [{"kieu": k, "muc": m, "nhan": "1"} for k in ["rename", "reorder", "comment", "deadcode"]
           for m in "123"]
    cap += [{"kieu": "cung_de", "muc": "", "nhan": "0"}, {"kieu": "khac_de", "muc": "", "nhan": "0"}]
    diem = [0.9] * 11 + [0.3, 0.6, 0.1]
    dong = tong_hop("jplag_avg", 0.5, diem, cap, diem, cap, 1.0)
    assert dong["recall_deadcode_3"] == 0.0
    assert dong["recall_deadcode"] == round(2 / 3, 4)
    assert dong["recall_muc_3"] == 0.75
    assert dong["fp_cung_de"] == 1 and dong["fp_khac_de"] == 0
    assert dong["diem_am_cung_de_max"] == 0.6
    assert dong["tp"] == 11 and dong["fn"] == 1
