import builtins
import csv
import itertools
import keyword
import os
import py_compile
import random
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


def doi_ten(source, rng):
    tree = parse(source)
    ten_cu = sorted(tim_ten_dinh_nghia(tree.root_node))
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


def dao_thu_tu_ham(source, rng):
    tree = parse(source)
    ham = [n for n in tree.root_node.named_children if n.type == "function_definition"]
    if len(ham) < 2:
        raise ValueError("can it nhat 2 ham cap cao nhat")
    van_ban = [n.text.decode("utf-8") for n in ham]
    thu_tu = list(range(len(ham)))
    while thu_tu == list(range(len(ham))):
        rng.shuffle(thu_tu)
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
        if dong[so_dong][:cot].strip() != "":
            continue
        ket_qua.append((so_dong, cot))
    return sorted(set(ket_qua))


def chen_dong(source, cac_chen):
    dong = source.split("\n")
    for so_dong, noi_dung in sorted(cac_chen, key=lambda c: c[0], reverse=True):
        dong[so_dong:so_dong] = noi_dung
    return "\n".join(dong)


def chen_chu_thich(source, rng):
    vi_tri = vi_tri_cau_lenh(source)
    so_luong = max(3, len(vi_tri) // 4)
    chon = rng.sample(vi_tri, min(so_luong, len(vi_tri)))
    cac_chen = [(d, [" " * c + rng.choice(CHU_THICH)]) for d, c in chon]
    return chen_dong(source, cac_chen)


def lenh_thua(rng, thut_le, stt):
    le = " " * thut_le
    kieu = rng.choice(["gan", "if", "pass"])
    if kieu == "gan":
        return [f"{le}bien_thua_{stt} = {rng.randint(0, 100)}"]
    if kieu == "if":
        return [f"{le}if False:", f"{le}    bien_thua_{stt} = {rng.randint(0, 100)}"]
    return [f"{le}pass"]


def chen_lenh_thua(source, rng):
    vi_tri = vi_tri_cau_lenh(source)
    so_luong = rng.randint(3, 6)
    chon = rng.sample(vi_tri, so_luong)
    cac_chen = [(d, lenh_thua(rng, c, i + 1)) for i, (d, c) in enumerate(chon)]
    return chen_dong(source, cac_chen)


BIEN_DOI = {
    "rename": doi_ten,
    "reorder": dao_thu_tu_ham,
    "comment": chen_chu_thich,
    "deadcode": chen_lenh_thua,
}


def kiem_tra_bien_dich(duong_dan):
    py_compile.compile(duong_dan, doraise=True)


def tao_cap(danh_sach_goc, rng):
    cap = []
    for ten in danh_sach_goc:
        for kieu in KIEU:
            cap.append((f"dataset/original/{ten}", f"dataset/{kieu}/{ten}", kieu, 1))
    tat_ca_am = list(itertools.combinations(danh_sach_goc, 2))
    for a, b in rng.sample(tat_ca_am, len(cap)):
        cap.append((f"dataset/original/{a}", f"dataset/original/{b}", "khac", 0))
    return cap


def main():
    rng = random.Random(SEED)
    thu_muc_goc = os.path.join(DATASET, "original")
    danh_sach_goc = sorted(n for n in os.listdir(thu_muc_goc) if n.endswith(".py"))
    for ten in danh_sach_goc:
        kiem_tra_bien_dich(os.path.join(thu_muc_goc, ten))
        with open(os.path.join(thu_muc_goc, ten), encoding="utf-8") as f:
            source = f.read()
        for kieu in KIEU:
            moi = BIEN_DOI[kieu](source, rng)
            thu_muc = os.path.join(DATASET, kieu)
            os.makedirs(thu_muc, exist_ok=True)
            duong_dan = os.path.join(thu_muc, ten)
            with open(duong_dan, "w", encoding="utf-8", newline="\n") as f:
                f.write(moi)
            kiem_tra_bien_dich(duong_dan)
    cap = tao_cap(danh_sach_goc, rng)
    with open(os.path.join(DATASET, "pairs.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["file_a", "file_b", "kieu", "nhan"])
        writer.writerows(cap)
    so_duong = sum(1 for c in cap if c[3] == 1)
    print(f"Da sinh {len(danh_sach_goc)} bai x {len(KIEU)} kieu bien doi, tat ca qua py_compile.")
    print(f"pairs.csv: {so_duong} cap duong tinh, {len(cap) - so_duong} cap am tinh.")


if __name__ == "__main__":
    main()
