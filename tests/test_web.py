import io
import json
import logging
import os

import pytest

import web.app as web_app
from web.storage import FIELDS, SKELETON_FIELDS, LocalStorage

SAMPLES = os.path.join(os.path.dirname(os.path.dirname(__file__)), "samples")


def sample(name):
    with open(os.path.join(SAMPLES, name), "rb") as f:
        return f.read()


def upload(data, name):
    return (io.BytesIO(data), name)


API_KEY = "khoa-kiem-thu-123"


@pytest.fixture
def raw_client(tmp_path, monkeypatch):
    monkeypatch.setenv("API_KEY", API_KEY)
    monkeypatch.setattr(web_app, "storage", LocalStorage(str(tmp_path)))
    web_app.app.config["TESTING"] = True
    return web_app.app.test_client()


@pytest.fixture
def client(raw_client):
    raw_client.environ_base["HTTP_X_API_KEY"] = API_KEY
    return raw_client


def submit(client, ma, nhom, data, name="bai.py"):
    return client.post("/api/submit", data={"ma_bai_tap": ma, "nhom": nhom, "file": upload(data, name)})


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    body = res.get_json()
    assert body["trang_thai"] == "ok"
    assert body["luu_tru"] == "local"
    assert (body["k"], body["w"], body["nguong"]) == (7, 10, 0.5556)


def test_cac_trang_html(client):
    for url in ("/", "/so-sanh", "/bao-cao"):
        assert client.get(url).status_code == 200


def test_compare_doi_ten(client):
    res = client.post("/api/compare", data={
        "file_a": upload(sample("bai_goc.py"), "bai_goc.py"),
        "file_b": upload(sample("bai_doi_ten.py"), "bai_doi_ten.py"),
    })
    body = res.get_json()
    assert res.status_code == 200
    assert body["do_tuong_dong"] >= 0.5
    assert body["dong_trung_a"] and body["dong_trung_b"]


def test_compare_bai_khac(client, tmp_path):
    res = client.post("/api/compare", data={
        "file_a": upload(sample("bai_goc.py"), "bai_goc.py"),
        "file_b": upload(sample("bai_khac.py"), "bai_khac.py"),
    })
    assert res.status_code == 200
    assert res.get_json()["do_tuong_dong"] < 0.5
    assert os.listdir(tmp_path) == []


def test_submit_va_report(client, tmp_path):
    res1 = submit(client, "bt01", "nhom1", sample("bai_goc.py"), "bai_goc.py")
    assert res1.status_code == 200
    assert res1.get_json()["trung"] == []

    res2 = submit(client, "bt01", "nhom2", sample("bai_doi_ten.py"), "bai_doi_ten.py")
    trung = res2.get_json()["trung"]
    assert len(trung) == 1 and trung[0]["nhom"] == "nhom1"

    res3 = submit(client, "bt01", "nhom3", sample("bai_khac.py"), "bai_khac.py")
    assert res3.get_json()["trung"] == []

    submit(client, "bt02", "nhom4", sample("bai_goc.py"))

    report = client.get("/api/report/bt01").get_json()
    assert report["so_bai"] == 3
    assert len(report["cap_trung"]) == 1
    cap = report["cap_trung"][0]
    assert {cap["bai_a"]["nhom"], cap["bai_b"]["nhom"]} == {"nhom1", "nhom2"}


def test_khong_luu_ma_nguon(client, tmp_path):
    source = sample("bai_goc.py")
    submit(client, "bt01", "nhom1", source)
    with open(tmp_path / "bt01.json", encoding="utf-8") as f:
        text = f.read()
    doc = json.loads(text)[0]
    assert set(doc) == set(FIELDS)
    assert "def " not in text
    assert source.decode("utf-8").splitlines()[0] not in text


@pytest.mark.parametrize("data, name, thong_bao", [
    (b"print(1)\n", "bai.txt", "không phải file Python"),
    (b"", "bai.py", "rỗng"),
    (b"   \n\n", "bai.py", "rỗng"),
    (b"def f(:\n", "bai.py", "lỗi cú pháp"),
    (b"x = 1\n" * 40000, "bai.py", "vượt quá 200KB"),
    (b"\xff\xfe\x00", "bai.py", "UTF-8"),
])
def test_loi_dau_vao(client, data, name, thong_bao):
    res = submit(client, "bt01", "nhom1", data, name)
    assert res.status_code == 400
    assert thong_bao in res.get_json()["loi"]

    res = client.post("/api/compare", data={"file_a": upload(data, name), "file_b": upload(b"x = 1\n", "b.py")})
    assert res.status_code == 400
    assert thong_bao in res.get_json()["loi"]


def test_thieu_truong(client):
    res = client.post("/api/submit", data={"ma_bai_tap": "bt01", "nhom": "nhom1"})
    assert res.status_code == 400
    assert "Chưa chọn file" in res.get_json()["loi"]

    res = submit(client, "bt 01/..", "nhom1", b"x = 1\n")
    assert res.status_code == 400
    assert "Mã bài tập" in res.get_json()["loi"]

    res = client.post("/api/compare", data={"file_a": upload(b"x = 1\n", "a.py")})
    assert res.status_code == 400


def test_report_ma_khong_hop_le(client):
    assert client.get("/api/report/bt%2001").status_code == 400
    body = client.get("/api/report/chua_co").get_json()
    assert body["so_bai"] == 0 and body["cap_trung"] == []


def test_loi_api_tra_ve_json(client):
    for url in ("/api/report/..%2Fx", "/api/khong-co"):
        res = client.get(url)
        assert res.status_code == 404 and "loi" in res.get_json()
    assert "loi" in client.get("/api/submit").get_json()


def test_health_va_trang_khong_can_key(raw_client):
    for url in ("/health", "/", "/so-sanh", "/bao-cao"):
        assert raw_client.get(url).status_code == 200


@pytest.mark.parametrize("headers", [{}, {"X-API-Key": "sai"}, {"X-API-Key": ""}, {"X-API-Key": "khóa"}])
def test_api_thieu_hoac_sai_key(raw_client, tmp_path, headers):
    res = raw_client.get("/api/report/bt01", headers=headers)
    assert res.status_code == 401
    assert "API key" in res.get_json()["loi"]

    res = raw_client.post("/api/submit", headers=headers, data={
        "ma_bai_tap": "bt01", "nhom": "nhom1", "file": upload(sample("bai_goc.py"), "bai_goc.py")})
    assert res.status_code == 401
    assert os.listdir(tmp_path) == []

    res = raw_client.post("/api/compare", headers=headers, data={
        "file_a": upload(b"x = 1\n", "a.py"), "file_b": upload(b"x = 1\n", "b.py")})
    assert res.status_code == 401


def test_chua_dat_api_key_thi_tu_choi(client, monkeypatch):
    monkeypatch.delenv("API_KEY")
    res = client.get("/api/report/bt01")
    assert res.status_code == 401
    assert "chưa cấu hình" in res.get_json()["loi"]
    monkeypatch.setenv("API_KEY", "")
    assert client.get("/api/report/bt01", headers={"X-API-Key": ""}).status_code == 401


def test_gioi_han_kich_thuoc(client):
    assert web_app.app.config["MAX_CONTENT_LENGTH"] > 0
    big = b"x = 1\n" * 120000
    res = client.post("/api/compare", data={"file_a": upload(big, "a.py"), "file_b": upload(big, "b.py")})
    assert res.status_code == 400


def test_log_khong_chua_ma_nguon(client, caplog):
    caplog.set_level(logging.INFO, logger=web_app.LOGGER_NAME)
    source = sample("bai_goc.py")
    submit(client, "bt01", "nhom1", source, "bai_goc.py")
    client.post("/api/compare", data={
        "file_a": upload(source, "bai_goc.py"),
        "file_b": upload(sample("bai_doi_ten.py"), "bai_doi_ten.py"),
    })
    records = [r for r in caplog.records if r.name == web_app.LOGGER_NAME]
    assert [r.hanh_dong for r in records] == ["submit", "compare"]
    sub = records[0]
    assert sub.ma_bai_tap == "bt01"
    assert sub.so_token > 0 and sub.so_dau_van > 0 and sub.thoi_gian_ms >= 0
    assert records[1].so_token > 0 and records[1].so_dau_van > 0

    lines = [line.strip() for line in source.decode("utf-8").splitlines() if len(line.strip()) > 8]
    for r in caplog.records:
        text = r.getMessage() + " " + str(vars(r))
        assert API_KEY not in text
        assert "def " not in text
        for line in lines:
            assert line not in text


MA_KHUNG = """import sys


def doc_so_nguyen():
    return int(sys.stdin.readline())


def doc_danh_sach():
    return list(map(int, sys.stdin.readline().split()))


def doc_ma_tran(so_dong):
    ket_qua = []
    for _ in range(so_dong):
        ket_qua.append(doc_danh_sach())
    return ket_qua


def in_ket_qua(gia_tri):
    sys.stdout.write(str(gia_tri) + "\\n")


def giai(n, a):
    pass


def main():
    n = doc_so_nguyen()
    a = doc_danh_sach()
    in_ket_qua(giai(n, a))


if __name__ == "__main__":
    main()
"""

GIAI_A = """def giai(n, a):
    tong = 0
    for x in a:
        if x % 2 == 0:
            tong += x
    return tong
"""

GIAI_B = """def giai(n, a):
    a.sort()
    lo, hi = 0, n - 1
    dem = 0
    while lo < hi:
        if a[lo] + a[hi] > 10:
            dem += hi - lo
            hi -= 1
        else:
            lo += 1
    return dem * 3
"""

CHO_TRONG = "def giai(n, a):\n    pass\n"
BAI_A = MA_KHUNG.replace(CHO_TRONG, GIAI_A).encode("utf-8")
BAI_B = MA_KHUNG.replace(CHO_TRONG, GIAI_B).encode("utf-8")


def upload_khung(client, ma, data, name="khung.py"):
    return client.post("/api/ma-khung", data={"ma_bai_tap": ma, "file": upload(data, name)})


def test_ma_khung_loc_khi_xem_report(client):
    submit(client, "bt01", "nhom1", BAI_A)
    res = submit(client, "bt01", "nhom2", BAI_B)
    assert len(res.get_json()["trung"]) == 1
    truoc = client.get("/api/report/bt01").get_json()
    assert truoc["co_ma_khung"] is False
    assert truoc["cap_trung"][0]["do_tuong_dong"] >= web_app.THRESHOLD

    res = upload_khung(client, "bt01", MA_KHUNG.encode("utf-8"))
    assert res.status_code == 200
    assert res.get_json()["so_dau_van"] > 0

    sau = client.get("/api/report/bt01").get_json()
    assert sau["co_ma_khung"] is True
    assert sau["so_bai"] == 2
    assert sau["cap_trung"] == []


def test_ma_khung_loc_khi_submit(client):
    upload_khung(client, "bt01", MA_KHUNG.encode("utf-8"))
    submit(client, "bt01", "nhom1", BAI_A)
    body = submit(client, "bt01", "nhom2", BAI_B).get_json()
    assert body["co_ma_khung"] is True
    assert body["so_dau_van_sau_loc"] < body["so_dau_van"]
    assert body["trung"] == []

    body = submit(client, "bt01", "nhom3", BAI_A).get_json()
    assert [t["nhom"] for t in body["trung"]] == ["nhom1"]

    body = submit(client, "bt02", "nhom4", BAI_A).get_json()
    assert body["co_ma_khung"] is False


def test_ma_khung_ghi_de_va_khong_luu_ma_nguon(client, tmp_path):
    upload_khung(client, "bt01", sample("bai_goc.py"), "khung_cu.py")
    upload_khung(client, "bt01", MA_KHUNG.encode("utf-8"), "khung_moi.py")
    files = os.listdir(tmp_path / "ma_khung")
    assert files == ["bt01.json"]
    with open(tmp_path / "ma_khung" / "bt01.json", encoding="utf-8") as f:
        text = f.read()
    doc = json.loads(text)
    assert set(doc) == set(SKELETON_FIELDS)
    assert doc["ten_file"] == "khung_moi.py"
    assert doc["k"] == web_app.K and doc["w"] == web_app.W
    assert "def " not in text and "import" not in text
    for line in MA_KHUNG.splitlines():
        if len(line.strip()) > 8:
            assert line.strip() not in text


def test_ma_khung_loi_dau_vao(client, raw_client, tmp_path):
    res = upload_khung(client, "bt 01", MA_KHUNG.encode("utf-8"))
    assert res.status_code == 400
    res = upload_khung(client, "bt01", b"def f(:\n")
    assert res.status_code == 400
    assert "lỗi cú pháp" in res.get_json()["loi"]
    res = client.post("/api/ma-khung", data={"ma_bai_tap": "bt01"})
    assert res.status_code == 400
    res = raw_client.post("/api/ma-khung", headers={"X-API-Key": "sai"},
                          data={"ma_bai_tap": "bt01", "file": upload(MA_KHUNG.encode("utf-8"), "k.py")})
    assert res.status_code == 401
    assert not os.path.exists(tmp_path / "ma_khung")
