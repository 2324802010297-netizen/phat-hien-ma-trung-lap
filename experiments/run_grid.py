import csv
import json
import os
import platform
import random
import sys
from importlib import metadata

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

THU_MUC_GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, THU_MUC_GOC)

from core.compare import similarity  # noqa: E402
from core.normalizer import normalize  # noqa: E402
from core.tokenizer import tokenize  # noqa: E402
from core.winnowing import fingerprint_tokens  # noqa: E402

SEED = 2024
DS_K = [3, 5, 7, 9, 12, 15]
DS_W = [2, 4, 6, 8, 10, 16]
DO_DO = ["containment", "jaccard"]
KIEU = ["rename", "reorder", "comment", "deadcode"]
TEN_KIEU = {"rename": "Doi ten", "reorder": "Dao thu tu ham", "comment": "Chen chu thich",
            "deadcode": "Chen lenh thua", "cung_de": "Cung de", "khac_de": "Khac de",
            "khac": "Cap am tinh"}
DUNG_SAI_F1 = 0.01
KET_QUA = os.path.join(THU_MUC_GOC, "experiments", "results")


def doc_cap():
    with open(os.path.join(THU_MUC_GOC, "dataset", "pairs.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def chia_tap(ds_ma_de, seed=SEED):
    ds = sorted(set(ds_ma_de))
    random.Random(seed).shuffle(ds)
    n_hl = round(len(ds) * 0.6)
    n_xt = round(len(ds) * 0.2)
    tap = {}
    for i, ma_de in enumerate(ds):
        tap[ma_de] = "huan_luyen" if i < n_hl else ("xac_thuc" if i < n_hl + n_xt else "kiem_tra")
    return tap


def doc_ma(cap):
    ma = {}
    for c in cap:
        for path in (c["file_a"], c["file_b"]):
            if path not in ma:
                with open(os.path.join(THU_MUC_GOC, path), encoding="utf-8") as f:
                    ma[path] = f.read()
    return ma


def doc_token(cap):
    return {path: normalize(tokenize(src)) for path, src in doc_ma(cap).items()}


def jaccard(fp_a, fp_b):
    hashes_a = set(item["hash"] for item in fp_a)
    hashes_b = set(item["hash"] for item in fp_b)
    hop = hashes_a | hashes_b
    if not hop:
        return 0.0
    return len(hashes_a & hashes_b) / len(hop)


HAM_DO = {"containment": similarity, "jaccard": jaccard}


def danh_gia(diem, nhan, nguong):
    tp = sum(1 for d, n in zip(diem, nhan) if d >= nguong and n == 1)
    fp = sum(1 for d, n in zip(diem, nhan) if d >= nguong and n == 0)
    fn = sum(1 for d, n in zip(diem, nhan) if d < nguong and n == 1)
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * p * r / (p + r) if p + r else 0.0
    return p, r, f1


def nguong_tot_nhat(diem, nhan):
    cac_diem = sorted(set(diem))
    tot = None
    for i, nguong in enumerate(cac_diem):
        p, r, f1 = danh_gia(diem, nhan, nguong)
        if tot is None or f1 > tot[3]:
            giua = (cac_diem[i - 1] + nguong) / 2 if i > 0 else nguong
            tot = (giua, p, r, f1)
    return tot


def tinh_diem(cap, token, k, w, do_do):
    dau_van = {}
    for c in cap:
        for path in (c["file_a"], c["file_b"]):
            if path not in dau_van:
                dau_van[path] = fingerprint_tokens(token[path], k, w)
    diem = [HAM_DO[do_do](dau_van[c["file_a"]], dau_van[c["file_b"]]) for c in cap]
    so_dau_van_tb = sum(len(v) for v in dau_van.values()) / len(dau_van)
    return diem, so_dau_van_tb


def chay_mot(cap, token, k, w, do_do):
    diem, so_dau_van_tb = tinh_diem(cap, token, k, w, do_do)
    nhan = [int(c["nhan"]) for c in cap]
    nguong, p, r, f1 = nguong_tot_nhat(diem, nhan)
    duong = [d for d, n in zip(diem, nhan) if n == 1]
    am = [d for d, n in zip(diem, nhan) if n == 0]
    dong = {"do_do": do_do, "k": k, "w": w, "nguong": round(nguong, 4), "precision": round(p, 4),
            "recall": round(r, 4), "f1": round(f1, 4), "so_dau_van_tb": round(so_dau_van_tb, 2),
            "khoang_cach": round(min(duong) - max(am), 4)}
    for kieu in KIEU + ["cung_de", "khac_de"]:
        cua_kieu = [d for d, c in zip(diem, cap) if c["kieu"] == kieu]
        dong["diem_tb_" + kieu] = round(sum(cua_kieu) / len(cua_kieu), 4)
    return dong


def chon_khuyen_nghi(bang):
    gan_tot = bang[bang["f1"] >= bang["f1"].max() - DUNG_SAI_F1]
    return gan_tot.sort_values(["khoang_cach", "so_dau_van_tb", "f1"],
                               ascending=[False, True, False]).iloc[0]


def ve_heatmap(bang, cot, tieu_de, nhan_mau, vmin, vmax, duong_dan, chu_thich=None, cmap="Blues"):
    fig, cac_ax = plt.subplots(1, len(DO_DO), figsize=(11, 4.8))
    for ax, do_do in zip(cac_ax, DO_DO):
        luoi = bang[bang["do_do"] == do_do].pivot(index="k", columns="w", values=cot)
        anh = ax.imshow(luoi.values, cmap=cmap, vmin=vmin, vmax=vmax)
        ax.set_xticks(range(len(luoi.columns)), labels=luoi.columns)
        ax.set_yticks(range(len(luoi.index)), labels=luoi.index)
        ax.set_xlabel("w (kich thuoc cua so)")
        ax.set_ylabel("k (do dai k-gram)")
        ax.set_title(do_do.capitalize())
        for i in range(len(luoi.index)):
            for j in range(len(luoi.columns)):
                gia_tri = luoi.values[i, j]
                ti_le = (gia_tri - vmin) / (vmax - vmin)
                dam = ti_le > 0.6 if cmap == "Blues" else abs(ti_le - 0.5) > 0.35
                ax.text(j, i, f"{gia_tri:.3f}", ha="center", va="center",
                        color="white" if dam else "#1a1a1a", fontsize=8)
    fig.colorbar(anh, ax=cac_ax, label=nhan_mau, shrink=0.85)
    fig.suptitle(tieu_de)
    if chu_thich:
        fig.text(0.5, 0.01, chu_thich, ha="center", fontsize=9, style="italic")
    fig.savefig(duong_dan, dpi=150, bbox_inches="tight")
    plt.close(fig)


def ve_do_ben(cap, diem, tot, duong_dan):
    mau_muc = {1: "#a9cdf2", 2: "#5a9be6", 3: "#1c5fae"}
    fig, ax = plt.subplots(figsize=(8, 4.6))
    rong = 0.26
    for j, muc in enumerate([1, 2, 3]):
        gia_tri = []
        for kieu in KIEU:
            d = [s for s, c in zip(diem, cap) if c["kieu"] == kieu and c["muc"] == str(muc)]
            gia_tri.append(sum(d) / len(d))
        vi_tri = [i + (j - 1) * rong for i in range(len(KIEU))]
        cot = ax.bar(vi_tri, gia_tri, width=rong - 0.02, color=mau_muc[muc], label=f"Muc {muc}")
        ax.bar_label(cot, labels=[f"{v:.2f}" for v in gia_tri], padding=2, fontsize=8)
    ax.axhline(tot["nguong"], color="#444444", linestyle="--", linewidth=1.2,
               label=f"Nguong = {tot['nguong']:.2f}")
    ax.set_xticks(range(len(KIEU)), labels=[TEN_KIEU[k] for k in KIEU])
    ax.set_ylim(0, 1.12)
    ax.set_ylabel(f"Do tuong dong trung binh ({tot['do_do']})")
    ax.set_title(f"Do ben theo kieu bien doi va cuong do - tap kiem tra "
                 f"(k={int(tot['k'])}, w={int(tot['w'])})")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.1))
    fig.tight_layout()
    fig.savefig(duong_dan, dpi=150)
    plt.close(fig)


def ve_am_tinh(cap, diem, tot, duong_dan):
    nhom = {"cung_de": "#257de0", "khac_de": "#f47230"}
    bins = [i / 20 for i in range(21)]
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    for kieu, mau in nhom.items():
        d = [s for s, c in zip(diem, cap) if c["kieu"] == kieu]
        ax.hist(d, bins=bins, color=mau, alpha=0.6, edgecolor="white", linewidth=1,
                label=f"{TEN_KIEU[kieu]} (n={len(d)}, TB={sum(d) / len(d):.2f})")
    ax.axvline(tot["nguong"], color="#444444", linestyle="--", linewidth=1.2,
               label=f"Nguong = {tot['nguong']:.2f}")
    ax.set_xlim(0, 1)
    ax.set_xlabel(f"Do tuong dong ({tot['do_do']})")
    ax.set_ylabel("So cap")
    ax.set_title(f"Phan bo diem cap am - tap kiem tra (k={int(tot['k'])}, w={int(tot['w'])})")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(duong_dan, dpi=150)
    plt.close(fig)


def danh_gia_kiem_tra(cap, token, cau_hinh):
    diem, _ = tinh_diem(cap, token, int(cau_hinh["k"]), int(cau_hinh["w"]), cau_hinh["do_do"])
    nhan = [int(c["nhan"]) for c in cap]
    p, r, f1 = danh_gia(diem, nhan, cau_hinh["nguong"])
    tp = sum(1 for d, n in zip(diem, nhan) if d >= cau_hinh["nguong"] and n == 1)
    fp = sum(1 for d, n in zip(diem, nhan) if d >= cau_hinh["nguong"] and n == 0)
    dong = {"do_do": cau_hinh["do_do"], "k": int(cau_hinh["k"]), "w": int(cau_hinh["w"]),
            "nguong": cau_hinh["nguong"], "so_cap": len(cap), "tp": tp, "fp": fp,
            "fn": sum(nhan) - tp, "tn": len(nhan) - sum(nhan) - fp,
            "precision": round(p, 4), "recall": round(r, 4), "f1": round(f1, 4)}
    return dong, diem


def main():
    cap = doc_cap()
    tap = chia_tap(c["nhom_goc"] for c in cap)
    os.makedirs(KET_QUA, exist_ok=True)
    with open(os.path.join(KET_QUA, "chia_tap.csv"), "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ma_de", "tap"])
        for ma_de in sorted(tap):
            writer.writerow([ma_de, tap[ma_de]])

    cap_xt = [c for c in cap if tap[c["nhom_goc"]] == "xac_thuc"]
    cap_kt = [c for c in cap if tap[c["nhom_goc"]] == "kiem_tra"]
    token = doc_token(cap_xt + cap_kt)

    bang = pd.DataFrame([chay_mot(cap_xt, token, k, w, d) for d in DO_DO for k in DS_K for w in DS_W])
    bang.to_csv(os.path.join(KET_QUA, "grid.csv"), index=False)
    tot = chon_khuyen_nghi(bang)

    ve_heatmap(bang, "f1", "F1 tot nhat tren tap xac thuc theo k va w", "F1", 0.97, 1.0,
               os.path.join(KET_QUA, "heatmap_f1.png"))
    ve_heatmap(bang, "khoang_cach", "Khoang cach an toan tren tap xac thuc theo k va w",
               "Khoang cach an toan", -0.25, 0.25, os.path.join(KET_QUA, "heatmap_khoang_cach.png"),
               "Diem thap nhat cap duong - diem cao nhat cap am (am = hai phan bo chong lan)", "RdBu")

    ket_qua = []
    dong, diem_kt = danh_gia_kiem_tra(cap_kt, token, tot)
    ket_qua.append(dict(dong, vai_tro="duoc_chon"))
    tot_khac = chon_khuyen_nghi(bang[bang["do_do"] != tot["do_do"]])
    dong_khac, _ = danh_gia_kiem_tra(cap_kt, token, tot_khac)
    ket_qua.append(dict(dong_khac, vai_tro="doi_chung"))
    pd.DataFrame(ket_qua).to_csv(os.path.join(KET_QUA, "ket_qua_kiem_tra.csv"), index=False)

    ve_do_ben(cap_kt, diem_kt, tot, os.path.join(KET_QUA, "do_ben_theo_cuong_do.png"))
    ve_am_tinh(cap_kt, diem_kt, tot, os.path.join(KET_QUA, "am_tinh.png"))

    tat_ca_file = {c["file_a"] for c in cap} | {c["file_b"] for c in cap}
    so_de = {t:sum(1 for v in tap.values() if v == t) for t in ("huan_luyen", "xac_thuc", "kiem_tra")}
    tai_lap = {
        "python": platform.python_version(),
        "tree_sitter": metadata.version("tree-sitter"),
        "tree_sitter_python": metadata.version("tree-sitter-python"),
        "seed": SEED,
        "lenh_chay": "python experiments/run_grid.py",
        "nguon_du_lieu": "IBM Project CodeNet Python800 (dataset/nguon_du_lieu.csv)",
        "so_file_goc": sum(1 for p in tat_ca_file if p.startswith("dataset/original/")),
        "so_file": len(tat_ca_file),
        "so_cap": len(cap),
        "so_de_theo_tap": so_de,
        "so_cap_theo_tap": {"xac_thuc": len(cap_xt), "kiem_tra": len(cap_kt)},
        "luoi": {"k": DS_K, "w": DS_W, "do_do": DO_DO},
        "tham_so_chon": {"do_do": tot["do_do"], "k": int(tot["k"]), "w": int(tot["w"]),
                         "nguong": float(tot["nguong"])},
    }
    duong_dan = os.path.join(KET_QUA, "tai_lap.json")
    cu = {}
    if os.path.exists(duong_dan):
        with open(duong_dan, encoding="utf-8") as f:
            cu = json.load(f)
    cu.update(tai_lap)
    with open(duong_dan, "w", encoding="utf-8") as f:
        json.dump(cu, f, ensure_ascii=False, indent=2)

    pd.set_option("display.width", 200)
    cot_in = ["do_do", "k", "w", "nguong", "precision", "recall", "f1", "so_dau_van_tb", "khoang_cach"]
    print(bang[cot_in].to_string(index=False))
    print(f"\nChia tap (so de): {so_de}")
    print(f"Chon tren tap xac thuc: {tot[cot_in].to_dict()}")
    print("\nKet qua tap kiem tra:")
    print(pd.DataFrame(ket_qua).to_string(index=False))
    print("\nDiem TB tap kiem tra theo kieu va muc:")
    for kieu in KIEU + ["cung_de", "khac_de"]:
        for muc in (["1", "2", "3"] if kieu in KIEU else [""]):
            d = [s for s, c in zip(diem_kt, cap_kt) if c["kieu"] == kieu and c["muc"] == muc]
            dat = sum(1 for s in d if s >= tot["nguong"])
            print(f"  {kieu:9s} muc {muc or '-'}: TB={sum(d) / len(d):.3f}  min={min(d):.3f}  "
                  f">=nguong {dat}/{len(d)}")


if __name__ == "__main__":
    main()
