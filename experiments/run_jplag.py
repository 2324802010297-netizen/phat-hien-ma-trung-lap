import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

THU_MUC_GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, THU_MUC_GOC)
sys.path.insert(0, os.path.join(THU_MUC_GOC, "experiments"))

from core.compare import similarity  # noqa: E402
from core.winnowing import fingerprint  # noqa: E402
from run_grid import KET_QUA, KIEU, TEN_KIEU, doc_cap, doc_ma, nguong_tot_nhat  # noqa: E402

PHIEN_BAN_JPLAG = "4.3.0"
FILE_JPLAG = os.path.join(THU_MUC_GOC, "tools", f"jplag-{PHIEN_BAN_JPLAG}-jar-with-dependencies.jar")
K, W = 12, 10
TEN_CONG_CU = {"nhom": f"Cong cu nhom (k={K}, w={W})", "jplag": f"JPlag {PHIEN_BAN_JPLAG}"}
MAU = {"nhom": "#257de0", "jplag": "#f47230"}


def ten_phang(path):
    thu_muc, ten = path.replace("\\", "/").split("/")[-2:]
    return thu_muc + "__" + ten


def doc_ket_qua_zip(duong_dan_zip):
    diem = {}
    with zipfile.ZipFile(duong_dan_zip) as z:
        for ten in z.namelist():
            ten_chuan = ten.replace("\\", "/")
            if "/" in ten_chuan or not ten_chuan.endswith(".json") or ten_chuan == "overview.json":
                continue
            du_lieu = json.loads(z.read(ten))
            diem[frozenset((du_lieu["id1"], du_lieu["id2"]))] = du_lieu["similarity"]
    return diem


def chay_jplag(ds_file):
    if not os.path.exists(FILE_JPLAG):
        sys.exit(f"Khong tim thay {FILE_JPLAG}. Tai tu https://github.com/jplag/JPlag/releases")
    with tempfile.TemporaryDirectory() as tam:
        dau_vao = os.path.join(tam, "bai")
        os.makedirs(dau_vao)
        for path in ds_file:
            shutil.copy(os.path.join(THU_MUC_GOC, path), os.path.join(dau_vao, ten_phang(path)))
        ket_qua = os.path.join(tam, "ket_qua")
        lenh = ["java", "-jar", FILE_JPLAG, "-l", "python3", "-n", "-1", "--cluster-skip",
                "-r", ket_qua, dau_vao]
        subprocess.run(lenh, check=True, capture_output=True, text=True)
        return doc_ket_qua_zip(ket_qua + ".zip")


def tong_hop(cong_cu, cap, diem):
    nhan = [int(c["nhan"]) for c in cap]
    nguong, p, r, f1 = nguong_tot_nhat(diem, nhan)
    duong = [d for d, n in zip(diem, nhan) if n == 1]
    am = [d for d, n in zip(diem, nhan) if n == 0]
    dong = {"cong_cu": cong_cu, "nguong": round(nguong, 4), "precision": round(p, 4),
            "recall": round(r, 4), "f1": round(f1, 4),
            "diem_duong_min": round(min(duong), 4), "diem_am_max": round(max(am), 4),
            "khoang_cach": round(min(duong) - max(am), 4)}
    for kieu in KIEU + ["khac"]:
        cua_kieu = [d for d, c in zip(diem, cap) if c["kieu"] == kieu]
        dong["diem_tb_" + kieu] = round(sum(cua_kieu) / len(cua_kieu), 4)
    return dong


def ve_so_sanh(bang, duong_dan):
    nhom = KIEU + ["khac"]
    x = range(len(nhom))
    rong = 0.38
    fig, ax = plt.subplots(figsize=(8, 4.8))
    for i, dong in enumerate(bang.to_dict("records")):
        gia_tri = [dong["diem_tb_" + kieu] for kieu in nhom]
        vi_tri = [v + (i - 0.5) * (rong + 0.02) for v in x]
        cot = ax.bar(vi_tri, gia_tri, width=rong, color=MAU[dong["cong_cu"]],
                     label=TEN_CONG_CU[dong["cong_cu"]])
        ax.bar_label(cot, labels=[f"{v:.2f}" for v in gia_tri], padding=3, fontsize=8, color="#333333")
    ax.set_xticks(list(x), labels=[TEN_KIEU[kieu] for kieu in nhom])
    ax.set_ylim(0, 1.12)
    ax.set_ylabel("Do tuong dong trung binh")
    ax.set_title("So sanh cong cu cua nhom va JPlag theo kieu bien doi")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(duong_dan, dpi=150)
    plt.close(fig)


def main():
    cap = doc_cap()
    ma = doc_ma(cap)

    dau_van = {path: fingerprint(src, K, W) for path, src in ma.items()}
    diem_nhom = [similarity(dau_van[c["file_a"]], dau_van[c["file_b"]]) for c in cap]

    diem_jplag_tat_ca = chay_jplag(list(ma))
    diem_jplag = [diem_jplag_tat_ca[frozenset((ten_phang(c["file_a"]), ten_phang(c["file_b"])))]
                  for c in cap]

    bang = pd.DataFrame([tong_hop("nhom", cap, diem_nhom), tong_hop("jplag", cap, diem_jplag)])
    os.makedirs(KET_QUA, exist_ok=True)
    bang.to_csv(os.path.join(KET_QUA, "so_sanh_jplag.csv"), index=False)
    ve_so_sanh(bang, os.path.join(KET_QUA, "so_sanh_jplag.png"))

    pd.set_option("display.width", 200)
    print(f"JPlag phien ban {PHIEN_BAN_JPLAG}, ngon ngu python3, so cap: {len(cap)}")
    print(bang.set_index("cong_cu").T.to_string())


if __name__ == "__main__":
    main()
