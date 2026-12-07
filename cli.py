import argparse
import csv
import itertools
import os
import sys

from core.compare import matched_regions, similarity
from core.tokenizer import CodeParseError
from core.winnowing import fingerprint


def load_fingerprint(path, k, w):
    try:
        with open(path, encoding="utf-8") as f:
            source = f.read()
        return fingerprint(source, k, w)
    except CodeParseError:
        print(f"Canh bao: {path} co loi cu phap, bo qua.", file=sys.stderr)
    except (OSError, UnicodeDecodeError) as e:
        print(f"Canh bao: khong doc duoc {path} ({e}), bo qua.", file=sys.stderr)
    return None


def list_py_files(folder):
    if not os.path.isdir(folder):
        sys.exit(f"Loi: khong tim thay thu muc {folder}")
    names = sorted(n for n in os.listdir(folder) if n.endswith(".py"))
    return [os.path.join(folder, n) for n in names]


def load_all(paths, k, w):
    result = {}
    for path in paths:
        fp = load_fingerprint(path, k, w)
        if fp is not None:
            result[path] = fp
    return result


def format_ranges(ranges):
    return ", ".join(f"{s}-{e}" for s, e in ranges) or "(khong co)"


def compare_two(file_a, file_b, k, w):
    fp_a = load_fingerprint(file_a, k, w)
    fp_b = load_fingerprint(file_b, k, w)
    if fp_a is None or fp_b is None:
        return 1
    regions = matched_regions(fp_a, fp_b)
    print(f"Do tuong dong: {similarity(fp_a, fp_b):.2%}")
    print(f"Dong trung trong {file_a}: {format_ranges(regions['a'])}")
    print(f"Dong trung trong {file_b}: {format_ranges(regions['b'])}")
    return 0


def compare_pairs(pairs, threshold):
    rows = []
    for (path_a, fp_a), (path_b, fp_b) in pairs:
        score = similarity(fp_a, fp_b)
        if score >= threshold:
            rows.append((path_a, path_b, score))
    rows.sort(key=lambda r: r[2], reverse=True)
    return rows


def print_table(rows, header_b):
    if not rows:
        print("Khong co cap nao vuot nguong.")
        return
    width = max(len(r[0]) for r in rows + [("File A",)])
    width_b = max(len(r[1]) for r in rows + [("", header_b)])
    print(f"{'File A':<{width}}  {header_b:<{width_b}}  Tuong dong")
    for a, b, score in rows:
        print(f"{a:<{width}}  {b:<{width_b}}  {score:.2%}")


def write_csv(rows, path, header_b):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["file_a", header_b, "similarity"])
        for a, b, score in rows:
            writer.writerow([a, b, f"{score:.4f}"])
    print(f"Da ghi ket qua vao {path}")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Phat hien ma Python trung lap bang winnowing")
    parser.add_argument("files", nargs="*", help="hai file .py can so sanh")
    parser.add_argument("--dir", help="thu muc chua cac bai can kiem tra")
    parser.add_argument("--ref", help="thu muc kho tham chieu (bai giai mau)")
    parser.add_argument("--k", type=int, default=7, help="do dai k-gram")
    parser.add_argument("--w", type=int, default=10, help="kich thuoc cua so")
    parser.add_argument("--threshold", type=float, default=0.5556, help="nguong tuong dong (0-1)")
    parser.add_argument("--csv", help="file CSV de luu ket qua")
    args = parser.parse_args(argv)

    if args.k < 1 or args.w < 1:
        parser.error("k va w phai >= 1")

    if not args.dir:
        if len(args.files) != 2:
            parser.error("can dung 2 file, hoac dung --dir")
        return compare_two(args.files[0], args.files[1], args.k, args.w)

    if args.files:
        parser.error("khong dung chung file le voi --dir")

    subs = load_all(list_py_files(args.dir), args.k, args.w)
    if args.ref:
        refs = load_all(list_py_files(args.ref), args.k, args.w)
        pairs = itertools.product(subs.items(), refs.items())
        header_b = "Bai mau"
    else:
        pairs = itertools.combinations(subs.items(), 2)
        header_b = "File B"

    rows = compare_pairs(pairs, args.threshold)
    print_table(rows, header_b)
    if args.csv:
        write_csv(rows, args.csv, "file_ref" if args.ref else "file_b")
    return 0


if __name__ == "__main__":
    sys.exit(main())
