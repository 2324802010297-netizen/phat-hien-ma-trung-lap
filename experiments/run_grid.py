import csv
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

THU_MUC_GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, THU_MUC_GOC)

from core.compare import similarity  # noqa: E402
from core.winnowing import fingerprint  # noqa: E402

DS_K = [3, 5, 7, 9, 12]
DS_W = [4, 6, 8, 10]
KIEU = ["rename", "reorder", "comment", "deadcode"]
TEN_KIEU = {"rename": "Doi ten", "reorder": "Dao thu tu ham", "comment": "Chen chu thich",
            "deadcode": "Chen lenh thua", "khac": "Cap am tinh"}
DUNG_SAI_F1 = 0.01
DUNG_SAI_DAU_VAN = 0.10
KET_QUA = os.path.join(THU_MUC_GOC, "experiments", "results")


def doc_cap():
    with open(os.path.join(THU_MUC_GOC, "dataset", "pairs.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def doc_ma(cap):
    ma = {}
    for c in cap:
        for path in (c["file_a"], c["file_b"]):
            if path not in ma:
                with open(os.path.join(THU_MUC_GOC, path), encoding="utf-8") as f:
                    ma[path] = f.read()
    return ma


def danh_gia(diem, nhan, nguong):
    tp = sum(1 for d, n in zip(diem, nhan) if d >= nguong and n == 1)
    fp = sum(1 for d, n in zip(diem, nhan) if d >= nguong and n == 0)
    fn = sum(1 for d, n in zip(diem, nhan) if d < nguong and n == 1)
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * p * r / (p + r) if p + r else 0.0
    return p, r, f1


def nguong_tot_nhat(diem, nhan):
    tot = None
    for nguong in sorted(set(diem)):
        p, r, f1 = danh_gia(diem, nhan, nguong)
        if tot is None or f1 > tot[3]:
            tot = (nguong, p, r, f1)
    return tot


def chay_mot(cap, ma, k, w):
    dau_van = {path: fingerprint(src, k, w) for path, src in ma.items()}
    diem = [similarity(dau_van[c["file_a"]], dau_van[c["file_b"]]) for c in cap]
    nhan = [int(c["nhan"]) for c in cap]
    nguong, p, r, f1 = nguong_tot_nhat(diem, nhan)
    dong = {"k": k, "w": w, "nguong": round(nguong, 4), "precision": round(p, 4),
            "recall": round(r, 4), "f1": round(f1, 4),
            "so_dau_van_tb": round(sum(len(v) for v in dau_van.values()) / len(dau_van), 2)}
    duong = [d for d, n in zip(diem, nhan) if n == 1]
    am = [d for d, n in zip(diem, nhan) if n == 0]
    dong["khoang_cach"] = round(min(duong) - max(am), 4)
    for kieu in KIEU + ["khac"]:
        cua_kieu = [d for d, c in zip(diem, cap) if c["kieu"] == kieu]
        dong["diem_tb_" + kieu] = round(sum(cua_kieu) / len(cua_kieu), 4)
    return dong


def chon_khuyen_nghi(bang):
    f1_max = bang["f1"].max()
    gan_tot = bang[bang["f1"] >= f1_max - DUNG_SAI_F1]
    it_dau_van = gan_tot[gan_tot["so_dau_van_tb"] <= gan_tot["so_dau_van_tb"].min() * (1 + DUNG_SAI_DAU_VAN)]
    return it_dau_van.sort_values(["khoang_cach", "f1"], ascending=False).iloc[0]


def ve_heatmap(bang, cot, tieu_de, nhan_mau, vmin, vmax, duong_dan, chu_thich=None):
    luoi = bang.pivot(index="k", columns="w", values=cot)
    fig, ax = plt.subplots(figsize=(6, 4.8))
    anh = ax.imshow(luoi.values, cmap="Blues", vmin=vmin, vmax=vmax)
    ax.set_xticks(range(len(luoi.columns)), labels=luoi.columns)
    ax.set_yticks(range(len(luoi.index)), labels=luoi.index)
    ax.set_xlabel("w (kich thuoc cua so)")
    ax.set_ylabel("k (do dai k-gram)")
    ax.set_title(tieu_de)
    nguong_mau = (vmin + vmax) / 2
    for i in range(len(luoi.index)):
        for j in range(len(luoi.columns)):
            gia_tri = luoi.values[i, j]
            mau = "white" if gia_tri > nguong_mau else "#1a1a1a"
            ax.text(j, i, f"{gia_tri:.3f}", ha="center", va="center", color=mau, fontsize=9)
    fig.colorbar(anh, ax=ax, label=nhan_mau)
    if chu_thich:
        fig.text(0.5, 0.02, chu_thich, ha="center", fontsize=10, style="italic")
    fig.tight_layout(rect=(0, 0.05 if chu_thich else 0, 1, 1))
    fig.savefig(duong_dan, dpi=150)
    plt.close(fig)


def ve_theo_kieu(dong, duong_dan):
    nhom = KIEU + ["khac"]
    gia_tri = [dong["diem_tb_" + kieu] for kieu in nhom]
    mau = ["#2a6fbb"] * len(KIEU) + ["#9a9a9a"]
    fig, ax = plt.subplots(figsize=(7, 4.5))
    cot = ax.bar([TEN_KIEU[kieu] for kieu in nhom], gia_tri, color=mau, width=0.6)
    ax.bar_label(cot, labels=[f"{v:.2f}" for v in gia_tri], padding=3, fontsize=9)
    ax.axhline(dong["nguong"], color="#c0392b", linestyle="--", linewidth=1.5,
               label=f"Nguong = {dong['nguong']:.2f}")
    ax.set_ylim(0, 1.1)
    ax.set_ylabel("Do tuong dong trung binh")
    ax.set_title(f"Diem trung binh theo kieu bien doi (k={int(dong['k'])}, w={int(dong['w'])})")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(duong_dan, dpi=150)
    plt.close(fig)


def main():
    cap = doc_cap()
    ma = doc_ma(cap)
    bang = pd.DataFrame([chay_mot(cap, ma, k, w) for k in DS_K for w in DS_W])
    os.makedirs(KET_QUA, exist_ok=True)
    bang.to_csv(os.path.join(KET_QUA, "grid.csv"), index=False)

    tot = chon_khuyen_nghi(bang)
    chu_thich_f1 = "F1 = 1.0 o moi cau hinh" if (bang["f1"] == 1.0).all() else None
    ve_heatmap(bang, "f1", "F1 tot nhat theo k va w", "F1", 0.5, 1.0,
               os.path.join(KET_QUA, "heatmap_f1.png"), chu_thich_f1)
    ve_heatmap(bang, "khoang_cach", "Khoang cach an toan theo k va w", "Khoang cach an toan",
               0.0, 1.0, os.path.join(KET_QUA, "heatmap_khoang_cach.png"),
               "Diem thap nhat cap duong - diem cao nhat cap am")
    ve_theo_kieu(tot, os.path.join(KET_QUA, "theo_kieu_bien_doi.png"))

    pd.set_option("display.width", 200)
    print(bang[["k", "w", "nguong", "precision", "recall", "f1", "so_dau_van_tb", "khoang_cach"]].to_string(index=False))
    print(f"\nF1 cao nhat: {bang['f1'].max():.4f}")
    print(f"Khuyen nghi: k={int(tot['k'])}, w={int(tot['w'])}, nguong={tot['nguong']}, "
          f"F1={tot['f1']}, so dau van TB={tot['so_dau_van_tb']}, khoang cach={tot['khoang_cach']}")


if __name__ == "__main__":
    main()
