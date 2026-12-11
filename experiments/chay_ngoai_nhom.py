"""Chay cong cu tren tap ngoai nhom (dataset/ngoai_nhom/pairs.csv) voi tham so da chon.

Tham so co dinh, lay tu experiments/results/tai_lap.json: containment, k=7, w=10, nguong 0.5556.
Diem Jaccard chi de tham khao, khong dung de du doan.
"""
import csv
import os
import sys

THU_MUC_GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, THU_MUC_GOC)

from core.compare import similarity  # noqa: E402
from core.normalizer import normalize  # noqa: E402
from core.tokenizer import tokenize  # noqa: E402
from core.winnowing import fingerprint_tokens  # noqa: E402

K = 7
W = 10
NGUONG = 0.5556
THU_MUC = os.path.join(THU_MUC_GOC, "dataset", "ngoai_nhom")
FILE_CAP = os.path.join(THU_MUC, "pairs.csv")
FILE_KET_QUA = os.path.join(THU_MUC, "ket_qua_ngoai_nhom.csv")

# Ly do cho cac cap du doan sai, ghi sau khi mo hai file ra doc. Khoa: (file_a, file_b).
GHI_CHU = {}


def jaccard(fp_a, fp_b):
    hashes_a = set(item["hash"] for item in fp_a)
    hashes_b = set(item["hash"] for item in fp_b)
    hop = hashes_a | hashes_b
    if not hop:
        return 0.0
    return len(hashes_a & hashes_b) / len(hop)


def dau_van(path, bo_nho):
    if path not in bo_nho:
        with open(os.path.join(THU_MUC_GOC, path), encoding="utf-8") as f:
            bo_nho[path] = fingerprint_tokens(normalize(tokenize(f.read())), K, W)
    return bo_nho[path]


def doc_cap(path=FILE_CAP):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cham(cap):
    bo_nho = {}
    ket_qua = []
    for c in cap:
        fp_a = dau_van(c["file_a"], bo_nho)
        fp_b = dau_van(c["file_b"], bo_nho)
        diem = similarity(fp_a, fp_b)
        nhan = int(c["nhan"])
        du_doan = 1 if diem >= NGUONG else 0
        ket_qua.append({
            "file_a": c["file_a"], "file_b": c["file_b"], "kieu": c["kieu"], "ma_de": c["ma_de"],
            "nhan": nhan, "containment": round(diem, 4), "jaccard_tham_khao": round(jaccard(fp_a, fp_b), 4),
            "du_doan": du_doan, "dung": int(du_doan == nhan),
            "ghi_chu": GHI_CHU.get((c["file_a"], c["file_b"]), ""),
        })
    return ket_qua


def thong_ke(ket_qua):
    tp = sum(1 for r in ket_qua if r["du_doan"] == 1 and r["nhan"] == 1)
    fp = sum(1 for r in ket_qua if r["du_doan"] == 1 and r["nhan"] == 0)
    fn = sum(1 for r in ket_qua if r["du_doan"] == 0 and r["nhan"] == 1)
    tn = sum(1 for r in ket_qua if r["du_doan"] == 0 and r["nhan"] == 0)
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * p * r / (p + r) if p + r else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "precision": p, "recall": r, "f1": f1}


def main():
    ket_qua = cham(doc_cap())
    with open(FILE_KET_QUA, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ket_qua[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(ket_qua)
    for r in ket_qua:
        print(f"{r['nhan']} {r['containment']:.4f} {r['jaccard_tham_khao']:.4f} "
              f"{'dung' if r['dung'] else 'SAI '} {r['file_a']} {r['file_b']}")
    tk = thong_ke(ket_qua)
    print(f"containment, k={K}, w={W}, nguong={NGUONG}, so cap={len(ket_qua)}")
    print(f"TP={tk['tp']} FP={tk['fp']} FN={tk['fn']} TN={tk['tn']}")
    print(f"Precision={tk['precision']:.4f} Recall={tk['recall']:.4f} F1={tk['f1']:.4f}")


if __name__ == "__main__":
    main()
