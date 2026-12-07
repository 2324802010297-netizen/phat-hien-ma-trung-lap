import itertools
import os
import re

from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import RequestEntityTooLarge

from core.compare import matched_regions, similarity
from core.tokenizer import CodeParseError
from core.winnowing import fingerprint
from web.storage import get_storage, make_document

K = int(os.environ.get("K", "12"))
W = int(os.environ.get("W", "10"))
THRESHOLD = float(os.environ.get("THRESHOLD", "0.5"))
MAX_FILE_SIZE = 200 * 1024
NAME_PATTERN = re.compile(r"^[A-Za-z0-9_-]{1,50}$")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 3 * MAX_FILE_SIZE
app.json.ensure_ascii = False
storage = get_storage()


class InputError(Exception):
    pass


@app.errorhandler(InputError)
def handle_input_error(error):
    return jsonify({"loi": str(error)}), 400


@app.errorhandler(RequestEntityTooLarge)
def handle_too_large(error):
    return jsonify({"loi": "Dữ liệu gửi lên quá lớn (mỗi file tối đa 200KB)."}), 400


def read_code(field):
    f = request.files.get(field)
    if f is None or not f.filename:
        raise InputError("Chưa chọn file mã nguồn.")
    name = os.path.basename(f.filename)[:100]
    if not name.lower().endswith(".py"):
        raise InputError(f"File {name} không phải file Python (.py).")
    data = f.read(MAX_FILE_SIZE + 1)
    if len(data) > MAX_FILE_SIZE:
        raise InputError(f"File {name} vượt quá 200KB.")
    try:
        source = data.decode("utf-8")
    except UnicodeDecodeError:
        raise InputError(f"File {name} không phải văn bản UTF-8.")
    if not source.strip():
        raise InputError(f"File {name} rỗng.")
    try:
        fp = fingerprint(source, K, W)
    except CodeParseError:
        raise InputError(f"File {name} có lỗi cú pháp Python.")
    return name, len(source.splitlines()), fp


def read_name(field, label):
    value = request.form.get(field, "").strip()
    if not NAME_PATTERN.match(value):
        raise InputError(f"{label} không hợp lệ (chỉ gồm chữ không dấu, số, '_' hoặc '-', tối đa 50 ký tự).")
    return value


def summary(doc):
    return {"id": doc["id"], "nhom": doc["nhom"], "ten_file": doc["ten_file"], "ngay_nop": doc["ngay_nop"]}


@app.route("/")
def page_submit():
    return render_template("nop_bai.html")


@app.route("/so-sanh")
def page_compare():
    return render_template("so_sanh.html")


@app.route("/bao-cao")
def page_report():
    return render_template("bao_cao.html")


@app.route("/health")
def health():
    return jsonify({"trang_thai": "ok", "luu_tru": storage.kind, "k": K, "w": W, "nguong": THRESHOLD})


@app.route("/api/submit", methods=["POST"])
def api_submit():
    ma_bai_tap = read_name("ma_bai_tap", "Mã bài tập")
    nhom = read_name("nhom", "Tên nhóm")
    ten_file, so_dong, fp = read_code("file")
    doc = make_document(ma_bai_tap, nhom, ten_file, K, W, fp, so_dong)

    trung = []
    for old in storage.list_by_assignment(ma_bai_tap):
        if old["k"] != K or old["w"] != W:
            continue
        score = similarity(doc["fingerprints"], old["fingerprints"])
        if score >= THRESHOLD:
            trung.append(dict(summary(old), do_tuong_dong=round(score, 4)))
    trung.sort(key=lambda item: item["do_tuong_dong"], reverse=True)

    storage.save(doc)
    return jsonify({
        "id": doc["id"],
        "ma_bai_tap": ma_bai_tap,
        "so_dau_van": len(doc["fingerprints"]),
        "nguong": THRESHOLD,
        "trung": trung,
    })


@app.route("/api/compare", methods=["POST"])
def api_compare():
    name_a, _, fp_a = read_code("file_a")
    name_b, _, fp_b = read_code("file_b")
    regions = matched_regions(fp_a, fp_b)
    return jsonify({
        "file_a": name_a,
        "file_b": name_b,
        "do_tuong_dong": round(similarity(fp_a, fp_b), 4),
        "nguong": THRESHOLD,
        "dong_trung_a": regions["a"],
        "dong_trung_b": regions["b"],
    })


@app.route("/api/report/<ma_bai_tap>")
def api_report(ma_bai_tap):
    if not NAME_PATTERN.match(ma_bai_tap):
        raise InputError("Mã bài tập không hợp lệ.")
    docs = [d for d in storage.list_by_assignment(ma_bai_tap) if d["k"] == K and d["w"] == W]
    cap = []
    for a, b in itertools.combinations(docs, 2):
        score = similarity(a["fingerprints"], b["fingerprints"])
        if score >= THRESHOLD:
            cap.append({"bai_a": summary(a), "bai_b": summary(b), "do_tuong_dong": round(score, 4)})
    cap.sort(key=lambda item: item["do_tuong_dong"], reverse=True)
    return jsonify({"ma_bai_tap": ma_bai_tap, "so_bai": len(docs), "nguong": THRESHOLD, "cap_trung": cap})
