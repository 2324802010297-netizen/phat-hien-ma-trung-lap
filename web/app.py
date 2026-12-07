import hmac
import itertools
import json
import logging
import os
import re
import sys
import time
from datetime import datetime, timezone

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import HTTPException, RequestEntityTooLarge

from core.compare import matched_regions, similarity
from core.normalizer import normalize
from core.tokenizer import CodeParseError, tokenize
from core.winnowing import fingerprint_tokens
from web.storage import StorageUnavailable, get_storage, make_document, make_skeleton

load_dotenv()

LOGGER_NAME = "clone_detector"
if os.environ.get("APPLICATIONINSIGHTS_CONNECTION_STRING"):
    from azure.monitor.opentelemetry import configure_azure_monitor

    configure_azure_monitor(logger_name=LOGGER_NAME)

logger = logging.getLogger(LOGGER_NAME)
logger.setLevel(logging.INFO)
stdout_handler = logging.StreamHandler(sys.stdout)
stdout_handler.setFormatter(logging.Formatter("%(message)s"))
logger.addHandler(stdout_handler)

K = int(os.environ.get("K", "7"))
W = int(os.environ.get("W", "10"))
THRESHOLD = float(os.environ.get("THRESHOLD", "0.5556"))
MAX_FILE_SIZE = 200 * 1024
NAME_PATTERN = re.compile(r"^[A-Za-z0-9_-]{1,50}$")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 3 * MAX_FILE_SIZE
app.json.ensure_ascii = False
storage = get_storage()


class InputError(Exception):
    pass


@app.before_request
def check_api_key():
    if not request.path.startswith("/api/"):
        return None
    expected = os.environ.get("API_KEY", "")
    if not expected:
        return jsonify({"loi": "Máy chủ chưa cấu hình API key, không thể dùng API."}), 401
    given = request.headers.get("X-API-Key", "")
    if not hmac.compare_digest(given.encode("utf-8"), expected.encode("utf-8")):
        return jsonify({"loi": "Thiếu hoặc sai API key (header X-API-Key)."}), 401
    return None


@app.errorhandler(InputError)
def handle_input_error(error):
    return jsonify({"loi": str(error)}), 400


@app.errorhandler(RequestEntityTooLarge)
def handle_too_large(error):
    return jsonify({"loi": "Dữ liệu gửi lên quá lớn (mỗi file tối đa 200KB)."}), 400


@app.errorhandler(StorageUnavailable)
def handle_storage_error(error):
    write_log(logging.ERROR, "mat_ket_noi_db", duong_dan=request.path, loi=str(error))
    return jsonify({"loi": "Không kết nối được cơ sở dữ liệu, vui lòng thử lại sau."}), 503


@app.errorhandler(HTTPException)
def handle_http_error(error):
    if error.code >= 500:
        original = getattr(error, "original_exception", None) or error
        write_log(logging.ERROR, "loi_may_chu", duong_dan=request.path, loi=type(original).__name__)
    if not request.path.startswith("/api/"):
        return error
    return jsonify({"loi": f"Máy chủ báo lỗi {error.code}."}), error.code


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
        tokens = normalize(tokenize(source))
    except CodeParseError:
        raise InputError(f"File {name} có lỗi cú pháp Python.")
    return name, len(source.splitlines()), len(tokens), fingerprint_tokens(tokens, K, W)


def read_name(field, label):
    value = request.form.get(field, "").strip()
    if not NAME_PATTERN.match(value):
        raise InputError(f"{label} không hợp lệ (chỉ gồm chữ không dấu, số, '_' hoặc '-', tối đa 50 ký tự).")
    return value


def log_event(action, start, **fields):
    fields["thoi_gian_ms"] = round((time.perf_counter() - start) * 1000, 2)
    write_log(logging.INFO, action, **fields)


def write_log(level, action, **fields):
    line = {
        "thoi_diem": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
        "muc": logging.getLevelName(level),
        "hanh_dong": action,
    }
    line.update(fields)
    logger.log(level, json.dumps(line, ensure_ascii=False), extra=dict(fields, hanh_dong=action))


def skeleton_hashes(ma_bai_tap):
    skeleton = storage.get_skeleton(ma_bai_tap)
    if skeleton is None or skeleton["k"] != K or skeleton["w"] != W:
        return set()
    return set(skeleton["hashes"])


def remove_skeleton(fingerprints, khung):
    return [fp for fp in fingerprints if fp["hash"] not in khung]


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
    try:
        db_ok = bool(storage.ping())
    except Exception as error:
        db_ok = False
        write_log(logging.ERROR, "health", luu_tru=storage.kind, loi=type(error).__name__)
    body = {
        "trang_thai": "ok" if db_ok else "loi",
        "luu_tru": storage.kind,
        "co_so_du_lieu": "ket_noi" if db_ok else "mat_ket_noi",
        "k": K,
        "w": W,
        "nguong": THRESHOLD,
    }
    return jsonify(body), 200 if db_ok else 503


@app.route("/api/submit", methods=["POST"])
def api_submit():
    start = time.perf_counter()
    ma_bai_tap = read_name("ma_bai_tap", "Mã bài tập")
    nhom = read_name("nhom", "Tên nhóm")
    ten_file, so_dong, so_token, fp = read_code("file")
    doc = make_document(ma_bai_tap, nhom, ten_file, K, W, fp, so_dong)
    khung = skeleton_hashes(ma_bai_tap)
    moi = remove_skeleton(doc["fingerprints"], khung)

    trung = []
    for old in storage.list_by_assignment(ma_bai_tap):
        if old["k"] != K or old["w"] != W:
            continue
        score = similarity(moi, remove_skeleton(old["fingerprints"], khung))
        if score >= THRESHOLD:
            trung.append(dict(summary(old), do_tuong_dong=round(score, 4)))
    trung.sort(key=lambda item: item["do_tuong_dong"], reverse=True)

    storage.save(doc)
    log_event("submit", start, ma_bai_tap=ma_bai_tap, so_token=so_token, so_dau_van=len(fp), so_trung=len(trung))
    return jsonify({
        "id": doc["id"],
        "ma_bai_tap": ma_bai_tap,
        "so_dau_van": len(doc["fingerprints"]),
        "so_dau_van_sau_loc": len(moi),
        "co_ma_khung": bool(khung),
        "nguong": THRESHOLD,
        "trung": trung,
    })


@app.route("/api/ma-khung", methods=["POST"])
def api_skeleton():
    start = time.perf_counter()
    ma_bai_tap = read_name("ma_bai_tap", "Mã bài tập")
    ten_file, _, so_token, fp = read_code("file")
    doc = make_skeleton(ma_bai_tap, ten_file, K, W, fp)
    storage.save_skeleton(doc)
    log_event("ma_khung", start, ma_bai_tap=ma_bai_tap, so_token=so_token, so_dau_van=len(doc["hashes"]))
    return jsonify({"ma_bai_tap": ma_bai_tap, "ten_file": ten_file, "so_dau_van": len(doc["hashes"])})


@app.route("/api/compare", methods=["POST"])
def api_compare():
    start = time.perf_counter()
    name_a, _, token_a, fp_a = read_code("file_a")
    name_b, _, token_b, fp_b = read_code("file_b")
    regions = matched_regions(fp_a, fp_b)
    score = round(similarity(fp_a, fp_b), 4)
    log_event("compare", start, ma_bai_tap="", so_token=token_a + token_b,
              so_dau_van=len(fp_a) + len(fp_b), do_tuong_dong=score)
    return jsonify({
        "file_a": name_a,
        "file_b": name_b,
        "do_tuong_dong": score,
        "nguong": THRESHOLD,
        "dong_trung_a": regions["a"],
        "dong_trung_b": regions["b"],
    })


@app.route("/api/report/<ma_bai_tap>")
def api_report(ma_bai_tap):
    if not NAME_PATTERN.match(ma_bai_tap):
        raise InputError("Mã bài tập không hợp lệ.")
    docs = [d for d in storage.list_by_assignment(ma_bai_tap) if d["k"] == K and d["w"] == W]
    khung = skeleton_hashes(ma_bai_tap)
    loc = {d["id"]: remove_skeleton(d["fingerprints"], khung) for d in docs}
    cap = []
    for a, b in itertools.combinations(docs, 2):
        score = similarity(loc[a["id"]], loc[b["id"]])
        if score >= THRESHOLD:
            cap.append({"bai_a": summary(a), "bai_b": summary(b), "do_tuong_dong": round(score, 4)})
    cap.sort(key=lambda item: item["do_tuong_dong"], reverse=True)
    return jsonify({"ma_bai_tap": ma_bai_tap, "so_bai": len(docs), "co_ma_khung": bool(khung),
                    "nguong": THRESHOLD, "cap_trung": cap})
