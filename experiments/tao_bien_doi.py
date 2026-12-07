import builtins
import csv
import itertools
import keyword
import math
import os
import py_compile
import random
import shutil
import sys

THU_MUC_GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, THU_MUC_GOC)

from core.tokenizer import _parser  # noqa: E402

DATASET = os.path.join(THU_MUC_GOC, "dataset")
SEED = 2024
KIEU = ["rename", "reorder", "comment", "deadcode"]

TU_GHEP = ["gia", "tri", "so", "bien", "phan", "tu", "dem", "ket", "qua", "mang",
           "du", "lieu", "chi", "muc", "tam", "nut", "hang", "cot", "dong", "khoi",
           "x", "y", "z", "item", "val", "data", "tmp", "res", "cur", "idx"]
CHU_THICH = ["# kiem tra dieu kien", "# xu ly du lieu", "# tinh toan ket qua",
             "# buoc tiep theo", "# TODO: toi uu sau", "# cap nhat bien",
             "# vong lap chinh", "# tra ve gia tri", "# ghi chu cua sinh vien",
             "# doan nay da sua lai", "# khoi tao", "# xem lai neu sai"]
TEN_CAM = set(keyword.kwlist) | set(dir(builtins)) | {"self", "cls"}


def parse(source):
    return _parser.parse(source.encode("utf-8"))


def duyet(node):
    yield node
    for child in node.children:
        yield from duyet(child)


def la_ten_phuong_thuc(node):
    p = node.parent
    return (p is not None and p.type == "function_definition" and p.child_by_field_name("name") == node
            and p.parent is not None and p.parent.parent is not None
            and p.parent.parent.type == "class_definition")


def lay_ten_trong_mau(node, ket_qua):
    if node is None:
        return
    if node.type == "identifier":
        ket_qua.add(node.text.decode())
    elif node.type in ("pattern_list", "tuple_pattern", "list_pattern", "tuple", "list",
                       "parenthesized_expression", "list_splat_pattern", "as_pattern_target"):
        for child in node.named_children:
            lay_ten_trong_mau(child, ket_qua)


def tim_ten_dinh_nghia(root):
    ten = set()
    for node in duyet(root):
        t = node.type
        if t in ("function_definition", "class_definition"):
            name = node.child_by_field_name("name")
            if not la_ten_phuong_thuc(name):
                ten.add(name.text.decode())
        elif t in ("parameters", "lambda_parameters"):
            for child in node.named_children:
                if child.type == "identifier":
                    ten.add(child.text.decode())
                elif child.type in ("default_parameter", "typed_parameter", "typed_default_parameter"):
                    name = child.child_by_field_name("name") or child.named_children[0]
                    if name.type == "identifier":
                        ten.add(name.text.decode())
                elif child.type in ("list_splat_pattern", "dictionary_splat_pattern"):
                    lay_ten_trong_mau(child.named_children[0], ten)
        elif t in ("assignment", "augmented_assignment"):
            lay_ten_trong_mau(node.child_by_field_name("left"), ten)
        elif t in ("for_statement", "for_in_clause"):
            lay_ten_trong_mau(node.child_by_field_name("left"), ten)
        elif t == "as_pattern":
            lay_ten_trong_mau(node.child_by_field_name("alias"), ten)
    return {x for x in ten if x not in TEN_CAM and not x.startswith("__")}


def sinh_ten_moi(rng, da_dung):
    while True:
        ten = "_".join(rng.sample(TU_GHEP, 2)) + str(rng.randint(1, 99))
        if ten not in da_dung:
            da_dung.add(ten)
            return ten


def thay_the(source_bytes, cac_thay_the):
    for start, end, moi in sorted(cac_thay_the, reverse=True):
        source_bytes = source_bytes[:start] + moi.encode("utf-8") + source_bytes[end:]
    return source_bytes


def doi_ten(source, rng, ti_le):
    tree = parse(source)
    ten_cu = sorted(tim_ten_dinh_nghia(tree.root_node))
    so_luong = max(1, math.ceil(len(ten_cu) * ti_le))
    ten_cu = rng.sample(ten_cu, min(so_luong, len(ten_cu)))
    da_dung = {n.text.decode() for n in duyet(tree.root_node) if n.type == "identifier"}
    bang = {ten: sinh_ten_moi(rng, da_dung) for ten in ten_cu}
    cac_thay_the = []
    for node in duyet(tree.root_node):
        if node.type != "identifier":
            continue
        ten = node.text.decode()
        if ten not in bang or la_ten_phuong_thuc(node):
            continue
        p = node.parent
        if p.type == "attribute" and p.child_by_field_name("attribute") == node:
            continue
        if p.type == "keyword_argument" and p.child_by_field_name("name") == node:
            continue
        if p.type in ("dotted_name", "aliased_import"):
            continue
        cac_thay_the.append((node.start_byte, node.end_byte, bang[ten]))
    return thay_the(source.encode("utf-8"), cac_thay_the).decode("utf-8")


def ham_cap_cao(root):
    ket_qua = []
    for node in root.named_children:
        dinh_nghia = node
        if node.type == "decorated_definition":
            dinh_nghia = node.child_by_field_name("definition")
        if dinh_nghia.type == "function_definition":
            ket_qua.append(node)
    return ket_qua


def dao_thu_tu_ham(source, rng, ti_le):
    tree = parse(source)
    ham = ham_cap_cao(tree.root_node)
    if len(ham) < 2:
        raise ValueError("can it nhat 2 ham cap cao nhat")
    so_luong = max(2, round(len(ham) * ti_le))
    vi_tri = sorted(rng.sample(range(len(ham)), so_luong))
    hoan_vi = list(vi_tri)
    while hoan_vi == vi_tri:
        rng.shuffle(hoan_vi)
    thu_tu = list(range(len(ham)))
    for cu, moi in zip(vi_tri, hoan_vi):
        thu_tu[cu] = moi
    van_ban = [n.text.decode("utf-8") for n in ham]
    cac_thay_the = [(n.start_byte, n.end_byte, van_ban[thu_tu[i]]) for i, n in enumerate(ham)]
    return thay_the(source.encode("utf-8"), cac_thay_the).decode("utf-8")


def vi_tri_cau_lenh(source):
    tree = parse(source)
    dong = source.split("\n")
    ket_qua = []
    for node in duyet(tree.root_node):
        if node.parent is None or node.parent.type not in ("module", "block"):
            continue
        if not node.is_named or node.type == "comment":
            continue
        so_dong, cot = node.start_point
        if dong[so_dong][:cot].strip() != "" or dong[so_dong].startswith("from __future__"):
            continue
        ket_qua.append((so_dong, dong[so_dong][:cot]))
    return sorted(set(ket_qua))


def chen_dong(source, cac_chen):
    dong = source.split("\n")
    for so_dong, noi_dung in sorted(cac_chen, key=lambda c: c[0], reverse=True):
        dong[so_dong:so_dong] = noi_dung
    return "\n".join(dong)


def chen_chu_thich(source, rng, moi_n_dong):
    cac_chen = []
    dong_truoc = 0
    for so_dong, le in vi_tri_cau_lenh(source):
        if so_dong - dong_truoc >= moi_n_dong:
            cac_chen.append((so_dong, [le + rng.choice(CHU_THICH)]))
            dong_truoc = so_dong
    return chen_dong(source, cac_chen)


def lenh_thua(rng, le, stt):
    thut_them = "	" if "	" in le else "    "
    kieu = rng.choice(["gan", "if", "pass"])
    if kieu == "gan":
        return [f"{le}bien_thua_{stt} = {rng.randint(0, 100)}"]
    if kieu == "if":
        return [f"{le}if False:", f"{le}{thut_them}bien_thua_{stt} = {rng.randint(0, 100)}"]
    return [f"{le}pass"]


def chen_lenh_thua(source, rng, moi_n_lenh):
    vi_tri = vi_tri_cau_lenh(source)
    chon = vi_tri[moi_n_lenh::moi_n_lenh] or vi_tri[-1:]
    cac_chen = [(d, lenh_thua(rng, le, i + 1)) for i, (d, le) in enumerate(chon)]
    return chen_dong(source, cac_chen)


BIEN_DOI = {
    "rename": doi_ten,
    "reorder": dao_thu_tu_ham,
    "comment": chen_chu_thich,
    "deadcode": chen_lenh_thua,
}
MUC = {
    "rename": {"1": 0.3, "2": 0.6, "3": 1.0},
    "reorder": {"1": 0.2, "2": 0.5, "3": 1.0},
    "comment": {"1": 10, "2": 5, "3": 2},
    "deadcode": {"1": 10, "2": 5, "3": 3},
}


def kiem_tra_bien_dich(duong_dan):
    py_compile.compile(duong_dan, doraise=True)


def doc_nguon():
    with open(os.path.join(DATASET, "nguon_du_lieu.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    theo_de = {}
    for r in rows:
        theo_de.setdefault(r["ma_de"], []).append(r["ten_file"])
    return theo_de


def tao_cap(theo_de, rng):
    duong = []
    for ma_de, cac_file in sorted(theo_de.items()):
        for kieu in KIEU:
            for muc in MUC[kieu]:
                duong.append((f"dataset/original/{cac_file[0]}", f"dataset/{kieu}/{muc}/{cac_file[0]}",
                              kieu, muc, 1, ma_de))
    am_kho = []
    for ma_de, cac_file in sorted(theo_de.items()):
        for a, b in itertools.combinations(cac_file, 2):
            am_kho.append((f"dataset/original/{a}", f"dataset/original/{b}", "cung_de", "", 0, ma_de))
    tat_ca = [(ma_de, ten) for ma_de, cac_file in sorted(theo_de.items()) for ten in cac_file]
    khac_de = [(a, b) for a, b in itertools.combinations(tat_ca, 2) if a[0] != b[0]]
    so_am_de = len(duong) - len(am_kho)
    am_de = [(f"dataset/original/{a[1]}", f"dataset/original/{b[1]}", "khac_de", "", 0, a[0])
             for a, b in rng.sample(khac_de, so_am_de)]
    return duong + am_kho + am_de


def main():
    rng = random.Random(SEED)
    theo_de = doc_nguon()
    for kieu in KIEU:
        shutil.rmtree(os.path.join(DATASET, kieu), ignore_errors=True)
    so_file = 0
    for ma_de, cac_file in sorted(theo_de.items()):
        ten = cac_file[0]
        duong_dan_goc = os.path.join(DATASET, "original", ten)
        kiem_tra_bien_dich(duong_dan_goc)
        with open(duong_dan_goc, encoding="utf-8") as f:
            source = f.read()
        for kieu in KIEU:
            for muc, tham_so in MUC[kieu].items():
                moi = BIEN_DOI[kieu](source, rng, tham_so)
                thu_muc = os.path.join(DATASET, kieu, muc)
                os.makedirs(thu_muc, exist_ok=True)
                duong_dan = os.path.join(thu_muc, ten)
                with open(duong_dan, "w", encoding="utf-8", newline="\n") as f:
                    f.write(moi)
                kiem_tra_bien_dich(duong_dan)
                so_file += 1
    cap = tao_cap(theo_de, rng)
    with open(os.path.join(DATASET, "pairs.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["file_a", "file_b", "kieu", "muc", "nhan", "nhom_goc"])
        writer.writerows(cap)
    print(f"Da sinh {so_file} file bien doi tu {len(theo_de)} bai goc, tat ca qua py_compile.")
    for kieu in KIEU + ["cung_de", "khac_de"]:
        print(f"  {kieu}: {sum(1 for c in cap if c[2] == kieu)} cap")


if __name__ == "__main__":
    main()
