import os

from experiments.chay_ngoai_nhom import THU_MUC_GOC, doc_cap, thong_ke

CAP_DUONG_TINH_GIA = [{"s988028401", "s761273622"}, {"s409530365", "s979470036"}, {"s263761434", "s762784575"}]


def ma_bai(path):
    return os.path.basename(path)[:-3].split("_")[-1]


def test_tap_ngoai_nhom_du_cap():
    cap = doc_cap()
    assert sum(c["nhan"] == "1" for c in cap) == 6
    assert sum(c["nhan"] == "0" for c in cap) == 6
    for c in cap:
        for path in (c["file_a"], c["file_b"]):
            assert os.path.exists(os.path.join(THU_MUC_GOC, path))
    for c in cap:
        if c["nhan"] == "0":
            assert {ma_bai(c["file_a"]), ma_bai(c["file_b"])} not in CAP_DUONG_TINH_GIA
            assert c["file_a"] != c["file_b"]


def test_thong_ke():
    ket_qua = [{"nhan": 1, "du_doan": 1}, {"nhan": 1, "du_doan": 0},
               {"nhan": 0, "du_doan": 1}, {"nhan": 0, "du_doan": 0}]
    tk = thong_ke(ket_qua)
    assert (tk["tp"], tk["fp"], tk["fn"], tk["tn"]) == (1, 1, 1, 1)
    assert tk["precision"] == 0.5 and tk["recall"] == 0.5 and tk["f1"] == 0.5
