import csv
import json
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import zipfile
from itertools import combinations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

THU_MUC_GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, THU_MUC_GOC)
sys.path.insert(0, os.path.join(THU_MUC_GOC, "experiments"))

from core.normalizer import normalize  # noqa: E402
from core.tokenizer import tokenize  # noqa: E402
from core.winnowing import fingerprint_tokens  # noqa: E402
from run_grid import (HAM_DO, KET_QUA, KIEU, TEN_KIEU, danh_gia, doc_cap, doc_ma,  # noqa: E402
                      doc_token, nguong_tot_nhat, tinh_diem)

PHIEN_BAN_JPLAG = "4.3.0"
FILE_JPLAG = os.path.join(THU_MUC_GOC, "tools", f"jplag-{PHIEN_BAN_JPLAG}-jar-with-dependencies.jar")
THAM_SO_JPLAG = ["-l", "python3", "--cluster-skip"]
SO_LAN_DO = 3
CONG_CU = ["nhom", "jplag_avg", "jplag_max"]
MAU = {"nhom": "#257de0", "jplag_avg": "#f47230", "jplag_max": "#00b894"}


def doc_tai_lap():
    with open(os.path.join(KET_QUA, "tai_lap.json"), encoding="utf-8") as f:
        return json.load(f)


def doc_chia_tap():
    with open(os.path.join(KET_QUA, "chia_tap.csv"), encoding="utf-8") as f:
        return {dong["ma_de"]: dong["tap"] for dong in csv.DictReader(f)}


def ten_phang(path):
    thu_muc = path.replace("\\", "/").split("/")
    return "__".join(thu_muc[1:])


def doc_ket_qua_zip(duong_dan_zip):
    with zipfile.ZipFile(duong_dan_zip) as z:
        tong_quan = json.loads(z.read("overview.json"))
    diem = {}
    for do_do in tong_quan["metrics"]:
        diem[do_do["name"]] = {frozenset((c["first_submission"], c["second_submission"])): c["similarity"]
                               for c in do_do["topComparisons"]}
    return tong_quan, diem


def chay_jplag(ds_file, them=()):
    if not os.path.exists(FILE_JPLAG):
        sys.exit(f"Khong tim thay {FILE_JPLAG}. Tai tu https://github.com/jplag/JPlag/releases")
    with tempfile.TemporaryDirectory() as tam:
        dau_vao = os.path.join(tam, "bai")
        os.makedirs(dau_vao)
        for path in ds_file:
            shutil.copy(os.path.join(THU_MUC_GOC, path), os.path.join(dau_vao, ten_phang(path)))
        ket_qua = os.path.join(tam, "ket_qua")
        bat_dau = time.perf_counter()
        subprocess.run(["java", "-jar", FILE_JPLAG] + THAM_SO_JPLAG + list(them) + ["-r", ket_qua, dau_vao],
                       check=True, capture_output=True, text=True)
        thoi_gian = time.perf_counter() - bat_dau
        tong_quan, diem = doc_ket_qua_zip(ket_qua + ".zip")
    return tong_quan, diem, thoi_gian


def chay_nhom_moi_cap(ds_file, k, w, do_do):
    bat_dau = time.perf_counter()
    dau_van = {}
    for path, src in doc_ma([{"file_a": p, "file_b": p} for p in ds_file]).items():
        dau_van[path] = fingerprint_tokens(normalize(tokenize(src)), k, w)
    for a, b in combinations(ds_file, 2):
        HAM_DO[do_do](dau_van[a], dau_van[b])
    return time.perf_counter() - bat_dau


def tong_hop(cong_cu, nguong, diem_xt, cap_xt, diem_kt, cap_kt, thoi_gian):
    nhan_xt = [int(c["nhan"]) for c in cap_xt]
    nhan_kt = [int(c["nhan"]) for c in cap_kt]
    _, _, f1_xt = danh_gia(diem_xt, nhan_xt, nguong)
    p, r, f1 = danh_gia(diem_kt, nhan_kt, nguong)
    tp = sum(1 for d, n in zip(diem_kt, nhan_kt) if d >= nguong and n == 1)
    fp = sum(1 for d, n in zip(diem_kt, nhan_kt) if d >= nguong and n == 0)
    dong = {"cong_cu": cong_cu, "nguong_chon_tren_xac_thuc": round(nguong, 4), "f1_xac_thuc": round(f1_xt, 4),
            "tp": tp, "fp": fp, "fn": sum(nhan_kt) - tp, "tn": len(nhan_kt) - sum(nhan_kt) - fp,
            "precision": round(p, 4), "recall": round(r, 4), "f1": round(f1, 4)}
    for kieu in KIEU:
        for muc in ["1", "2", "3", None]:
            d = [s for s, c in zip(diem_kt, cap_kt) if c["kieu"] == kieu and (muc is None or c["muc"] == muc)]
            ten = f"recall_{kieu}" + (f"_{muc}" if muc else "")
            dong[ten] = round(sum(1 for s in d if s >= nguong) / len(d), 4)
    for muc in ["1", "2", "3"]:
        d = [s for s, c in zip(diem_kt, cap_kt) if c["kieu"] in KIEU and c["muc"] == muc]
        dong[f"recall_muc_{muc}"] = round(sum(1 for s in d if s >= nguong) / len(d), 4)
    duong = [s for s, n in zip(diem_kt, nhan_kt) if n == 1]
    dong["diem_duong_min"] = round(min(duong), 4)
    for kieu in ["cung_de", "khac_de"]:
        d = [s for s, c in zip(diem_kt, cap_kt) if c["kieu"] == kieu]
        dong[f"diem_am_{kieu}_max"] = round(max(d), 4)
        dong[f"fp_{kieu}"] = sum(1 for s in d if s >= nguong)
    dong["thoi_gian_s"] = round(thoi_gian, 2)
    return dong


def ten_hien_thi(dong):
    if dong["cong_cu"] == "nhom":
        return "Cong cu nhom (containment)"
    return f"JPlag {PHIEN_BAN_JPLAG} ({dong['cong_cu'].split('_')[1].upper()})"


def ve_cot(bang, nhom, cot, nhan_x, tieu_de, duong_dan):
    rong = 0.26
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    for i, dong in enumerate(bang.to_dict("records")):
        gia_tri = [dong[c] for c in cot]
        vi_tri = [v + (i - 1) * rong for v in range(len(nhom))]
        thanh = ax.bar(vi_tri, gia_tri, width=rong - 0.03, color=MAU[dong["cong_cu"]], label=ten_hien_thi(dong))
        ax.bar_label(thanh, labels=[f"{v:.2f}" for v in gia_tri], padding=2, fontsize=8, color="#333333")
    ax.set_xticks(range(len(nhom)), labels=nhan_x)
    ax.set_ylim(0, 1.12)
    ax.set_ylabel("Recall tren tap kiem tra")
    ax.set_title(tieu_de)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.1))
    fig.tight_layout()
    fig.savefig(duong_dan, dpi=150)
    plt.close(fig)


def main():
    tai_lap = doc_tai_lap()
    chon = tai_lap["tham_so_chon"]
    k, w, do_do = chon["k"], chon["w"], chon["do_do"]

    cap = doc_cap()
    tap = doc_chia_tap()
    cap_xt = [c for c in cap if tap[c["nhom_goc"]] == "xac_thuc"]
    cap_kt = [c for c in cap if tap[c["nhom_goc"]] == "kiem_tra"]
    ds_file = sorted({c["file_a"] for c in cap_xt + cap_kt} | {c["file_b"] for c in cap_xt + cap_kt})

    token = doc_token(cap_xt + cap_kt)
    diem = {"nhom": {}}
    diem["nhom"]["xt"], _ = tinh_diem(cap_xt, token, k, w, do_do)
    diem["nhom"]["kt"], _ = tinh_diem(cap_kt, token, k, w, do_do)

    tong_quan, diem_jplag, tg_xuat_het = chay_jplag(ds_file, ["-n", "-1"])
    tg_nhom, tg_jplag = [], []
    for _ in range(SO_LAN_DO):
        tg_nhom.append(chay_nhom_moi_cap(ds_file, k, w, do_do))
        tg_jplag.append(chay_jplag(ds_file)[2])
    if tong_quan["failed_submission_names"]:
        print("Canh bao: JPlag khong phan tich duoc", tong_quan["failed_submission_names"])
    so_cap_moi = len(ds_file) * (len(ds_file) - 1) // 2
    for ten, metric in (("jplag_avg", "AVG"), ("jplag_max", "MAX")):
        if len(diem_jplag[metric]) != so_cap_moi:
            sys.exit(f"JPlag tra ve {len(diem_jplag[metric])} cap, can {so_cap_moi}")
        diem[ten] = {t: [diem_jplag[metric][frozenset((ten_phang(c["file_a"]), ten_phang(c["file_b"])))]
                         for c in ds_cap] for t, ds_cap in (("xt", cap_xt), ("kt", cap_kt))}

    thoi_gian = {"nhom": statistics.median(tg_nhom), "jplag_avg": statistics.median(tg_jplag),
                 "jplag_max": statistics.median(tg_jplag)}
    bang = []
    for cong_cu in CONG_CU:
        if cong_cu == "nhom":
            nguong = chon["nguong"]
        else:
            nguong = nguong_tot_nhat(diem[cong_cu]["xt"], [int(c["nhan"]) for c in cap_xt])[0]
        bang.append(tong_hop(cong_cu, nguong, diem[cong_cu]["xt"], cap_xt, diem[cong_cu]["kt"], cap_kt,
                             thoi_gian[cong_cu]))
    bang = pd.DataFrame(bang)
    bang.to_csv(os.path.join(KET_QUA, "so_sanh_jplag.csv"), index=False)

    ve_cot(bang, KIEU, [f"recall_{kieu}" for kieu in KIEU], [TEN_KIEU[kieu] for kieu in KIEU],
           "Recall theo kieu bien doi - tap kiem tra (nguong chon tren tap xac thuc)",
           os.path.join(KET_QUA, "so_sanh_jplag.png"))
    ve_cot(bang, ["1", "2", "3"], [f"recall_muc_{m}" for m in "123"], ["Muc 1", "Muc 2", "Muc 3"],
           "Recall theo muc cuong do (gop 4 kieu) - tap kiem tra",
           os.path.join(KET_QUA, "so_sanh_jplag_cuong_do.png"))

    tai_lap = doc_tai_lap()
    tai_lap["jplag"] = {
        "phien_ban": PHIEN_BAN_JPLAG,
        "file": os.path.basename(FILE_JPLAG),
        "lenh": "java -jar " + os.path.basename(FILE_JPLAG) + " " + " ".join(THAM_SO_JPLAG) + " -n -1 -r <ket_qua> <thu_muc_bai>",
        "do_nhay_token_toi_thieu": tong_quan["match_sensitivity"],
        "do_do": ["AVG", "MAX"],
        "so_file": len(ds_file),
        "so_file_loi": len(tong_quan["failed_submission_names"]),
        "nguong_chon_tren_xac_thuc": {r["cong_cu"]: r["nguong_chon_tren_xac_thuc"] for _, r in bang.iterrows()},
        "do_thoi_gian": (f"trung vi {SO_LAN_DO} lan, so sanh moi cap {so_cap_moi} cap; JPlag gom khoi dong JVM, "
                         f"-n mac dinh (100); lan chay -n -1 de lay diem mat {round(tg_xuat_het, 1)} s"),
        "java": subprocess.run(["java", "-version"], capture_output=True, text=True).stderr.splitlines()[0],
        "lenh_chay": "python experiments/run_jplag.py",
    }
    with open(os.path.join(KET_QUA, "tai_lap.json"), "w", encoding="utf-8") as f:
        json.dump(tai_lap, f, ensure_ascii=False, indent=2)

    pd.set_option("display.width", 200)
    print(f"JPlag {PHIEN_BAN_JPLAG}, so file {len(ds_file)}, cap xac thuc {len(cap_xt)}, cap kiem tra {len(cap_kt)}")
    print(f"Thoi gian nhom: {tg_nhom}, JPlag: {tg_jplag}")
    print(bang.set_index("cong_cu").T.to_string())
    print("\nCap phan loai sai tren tap kiem tra:")
    for _, dong in bang.iterrows():
        cong_cu, nguong = dong["cong_cu"], dong["nguong_chon_tren_xac_thuc"]
        for s, c in zip(diem[cong_cu]["kt"], cap_kt):
            if (s >= nguong) != (c["nhan"] == "1"):
                print(f"  {cong_cu:9s} {s:.3f} {c['kieu']:8s} {c['muc'] or '-'} {c['file_a']} {c['file_b']}")


if __name__ == "__main__":
    main()
