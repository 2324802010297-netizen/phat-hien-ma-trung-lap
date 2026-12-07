import csv
import os
import random
import shutil
import sys
import tarfile

THU_MUC_GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, THU_MUC_GOC)

from core.tokenizer import _parser  # noqa: E402

DATASET = os.path.join(THU_MUC_GOC, "dataset")
FILE_NEN = os.path.join(DATASET, "raw", "Project_CodeNet_Python800.tar.gz")
SEED = 2024
SO_DE = 40
SO_LOI_GIAI = 3
DONG_MIN = 30
DONG_MAX = 150
SO_HAM_MIN = 2


def so_ham_cap_cao(root):
    dem = 0
    for node in root.named_children:
        if node.type == "decorated_definition":
            node = node.child_by_field_name("definition")
        if node.type == "function_definition":
            dem += 1
    return dem


def hop_le(source):
    so_dong = len(source.splitlines())
    if so_dong < DONG_MIN or so_dong > DONG_MAX or "def " not in source:
        return False
    try:
        compile(source, "<codenet>", "exec")
    except (SyntaxError, ValueError):
        return False
    tree = _parser.parse(source.encode("utf-8"))
    if tree.root_node.has_error:
        return False
    return so_ham_cap_cao(tree.root_node) >= SO_HAM_MIN


def doc_kho(duong_dan):
    kho = {}
    with tarfile.open(duong_dan, "r:gz") as tar:
        for member in tar:
            phan = member.name.split("/")
            if not member.isfile() or len(phan) != 3 or not phan[2].endswith(".py"):
                continue
            try:
                source = tar.extractfile(member).read().decode("utf-8")
            except UnicodeDecodeError:
                continue
            source = source.replace("\r\n", "\n")
            if DONG_MIN <= len(source.splitlines()) <= DONG_MAX and "def " in source:
                kho.setdefault(phan[1], {})[phan[2][:-3]] = (member.name, source)
    return kho


def chon(kho, rng):
    danh_sach_de = sorted(kho)
    rng.shuffle(danh_sach_de)
    ket_qua = []
    for ma_de in danh_sach_de:
        bai_nop = sorted(kho[ma_de])
        rng.shuffle(bai_nop)
        da_chon = []
        noi_dung_da_chon = set()
        for ma_bai in bai_nop:
            duong_dan, source = kho[ma_de][ma_bai]
            chuan = "\n".join(d.strip() for d in source.splitlines() if d.strip())
            if chuan in noi_dung_da_chon or not hop_le(source):
                continue
            noi_dung_da_chon.add(chuan)
            da_chon.append((ma_de, ma_bai, duong_dan, source))
            if len(da_chon) == SO_LOI_GIAI:
                break
        if len(da_chon) == SO_LOI_GIAI:
            ket_qua.append(da_chon)
        if len(ket_qua) == SO_DE:
            break
    return sorted(ket_qua, key=lambda nhom: nhom[0][0])


def main():
    if not os.path.exists(FILE_NEN):
        sys.exit(f"Khong tim thay {FILE_NEN}. Hay tai Project_CodeNet_Python800.tar.gz vao dataset/raw/.")
    rng = random.Random(SEED)
    kho = doc_kho(FILE_NEN)
    nhom_de = chon(kho, rng)
    thu_muc = os.path.join(DATASET, "original")
    shutil.rmtree(thu_muc, ignore_errors=True)
    os.makedirs(thu_muc)
    dong_csv = []
    for nhom in nhom_de:
        for ma_de, ma_bai, duong_dan, source in nhom:
            ten_file = f"{ma_de}_{ma_bai}.py"
            with open(os.path.join(thu_muc, ten_file), "w", encoding="utf-8", newline="\n") as f:
                f.write(source)
            dong_csv.append((ten_file, ma_de, ma_bai, duong_dan))
    with open(os.path.join(DATASET, "nguon_du_lieu.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ten_file", "ma_de", "ma_bai_nop", "duong_dan_goc_trong_codenet"])
        writer.writerows(dong_csv)
    print(f"Da chon {len(nhom_de)} de, {len(dong_csv)} loi giai vao dataset/original/.")


if __name__ == "__main__":
    main()
