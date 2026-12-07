import json
import logging

import mongomock
import pymongo
import pytest

import web.app as web_app
import web.storage as storage_module
from web.storage import FIELDS, SKELETON_FIELDS, LocalStorage, MongoStorage
from tests.test_web import API_KEY, BAI_A, BAI_B, MA_KHUNG, sample, submit, upload_khung


@pytest.fixture
def mongo():
    return MongoStorage("mongodb://gia-lap", client=mongomock.MongoClient())


@pytest.fixture
def client(mongo, monkeypatch):
    monkeypatch.setenv("API_KEY", API_KEY)
    monkeypatch.setattr(web_app, "storage", mongo)
    web_app.app.config["TESTING"] = True
    c = web_app.app.test_client()
    c.environ_base["HTTP_X_API_KEY"] = API_KEY
    return c


def test_tao_index(mongo):
    assert mongo.container is None
    assert mongo.ping()
    keys = [list(index["key"]) for index in mongo.container.list_indexes()]
    assert ["ma_bai_tap"] in keys
    assert mongo.container.database.name == "clonedb"
    assert mongo.container.name == "submissions"


def test_health_mongo(client):
    res = client.get("/health")
    assert res.status_code == 200
    body = res.get_json()
    assert body["luu_tru"] == "mongodb"
    assert body["co_so_du_lieu"] == "ket_noi"


def test_health_mat_ket_noi(client, mongo, monkeypatch):
    def loi():
        raise pymongo.errors.ServerSelectionTimeoutError("het thoi gian")

    monkeypatch.setattr(mongo, "ping", loi)
    res = client.get("/health")
    assert res.status_code == 503
    body = res.get_json()
    assert body["trang_thai"] == "loi"
    assert body["co_so_du_lieu"] == "mat_ket_noi"


class ClientHong:
    def __init__(self):
        self.hong = True
        self.that = mongomock.MongoClient()

    def __getitem__(self, name):
        if self.hong:
            raise pymongo.errors.ServerSelectionTimeoutError("het thoi gian")
        return self.that[name]

    @property
    def admin(self):
        if self.hong:
            raise pymongo.errors.ServerSelectionTimeoutError("het thoi gian")
        return self.that.admin


def test_khoi_dong_khi_atlas_mat_ket_noi(monkeypatch):
    monkeypatch.setenv("MONGODB_URI", "mongodb://127.0.0.1:1")
    assert storage_module.get_storage().kind == "mongodb"

    hong = ClientHong()
    monkeypatch.setenv("API_KEY", API_KEY)
    monkeypatch.setattr(web_app, "storage", MongoStorage("mongodb://gia-lap", client=hong))
    c = web_app.app.test_client()
    c.environ_base["HTTP_X_API_KEY"] = API_KEY

    res = c.get("/health")
    assert res.status_code == 503
    assert res.get_json()["co_so_du_lieu"] == "mat_ket_noi"
    for res in (c.get("/api/report/bt01"), submit(c, "bt01", "nhom1", sample("bai_goc.py"))):
        assert res.status_code == 503
        assert "cơ sở dữ liệu" in res.get_json()["loi"]

    hong.hong = False
    assert c.get("/health").status_code == 200
    assert submit(c, "bt01", "nhom1", sample("bai_goc.py")).status_code == 200
    assert c.get("/api/report/bt01").get_json()["so_bai"] == 1


def test_submit_va_report_mongo(client):
    assert submit(client, "bt01", "nhom1", sample("bai_goc.py")).get_json()["trung"] == []
    trung = submit(client, "bt01", "nhom2", sample("bai_doi_ten.py")).get_json()["trung"]
    assert [t["nhom"] for t in trung] == ["nhom1"]
    assert submit(client, "bt01", "nhom3", sample("bai_khac.py")).get_json()["trung"] == []
    submit(client, "bt02", "nhom4", sample("bai_goc.py"))

    report = client.get("/api/report/bt01").get_json()
    assert report["so_bai"] == 3
    assert len(report["cap_trung"]) == 1


def test_mongo_chi_luu_dau_van(client, mongo):
    source = sample("bai_goc.py")
    submit(client, "bt01", "nhom1", source)
    docs = list(mongo.container.find({}, {"_id": 0}))
    assert len(docs) == 1
    assert set(docs[0]) == set(FIELDS)
    text = json.dumps(docs, ensure_ascii=False)
    assert "def " not in text
    for line in source.decode("utf-8").splitlines():
        if len(line.strip()) > 8:
            assert line.strip() not in text


def test_ma_khung_mongo(client, mongo):
    upload_khung(client, "bt01", sample("bai_goc.py"), "khung_cu.py")
    upload_khung(client, "bt01", MA_KHUNG.encode("utf-8"), "khung_moi.py")
    docs = list(mongo.skeletons.find({}, {"_id": 0}))
    assert len(docs) == 1
    assert set(docs[0]) == set(SKELETON_FIELDS)
    assert docs[0]["ten_file"] == "khung_moi.py"
    assert "import" not in json.dumps(docs)

    submit(client, "bt01", "nhom1", BAI_A)
    body = submit(client, "bt01", "nhom2", BAI_B).get_json()
    assert body["co_ma_khung"] is True
    assert body["trung"] == []


def test_thu_tu_uu_tien(monkeypatch, tmp_path):
    monkeypatch.setattr(pymongo, "MongoClient", mongomock.MongoClient)
    monkeypatch.setattr(storage_module, "CosmosStorage", lambda endpoint, key: "cosmos")
    monkeypatch.chdir(tmp_path)

    monkeypatch.setenv("MONGODB_URI", "mongodb://gia-lap")
    monkeypatch.setenv("COSMOS_ENDPOINT", "https://gia-lap")
    monkeypatch.setenv("COSMOS_KEY", "khoa")
    assert isinstance(storage_module.get_storage(), MongoStorage)

    monkeypatch.setenv("MONGODB_URI", "")
    assert storage_module.get_storage() == "cosmos"

    monkeypatch.setenv("COSMOS_KEY", "")
    assert isinstance(storage_module.get_storage(), LocalStorage)


def test_log_json_mot_dong(client, caplog):
    caplog.set_level(logging.INFO, logger=web_app.LOGGER_NAME)
    assert web_app.stdout_handler in web_app.logger.handlers
    submit(client, "bt01", "nhom1", sample("bai_goc.py"))
    text = [r for r in caplog.records if r.name == web_app.LOGGER_NAME][-1].getMessage()
    assert "\n" not in text
    record = json.loads(text)
    assert record["hanh_dong"] == "submit"
    assert record["muc"] == "INFO"
    assert record["ma_bai_tap"] == "bt01"
    assert record["so_dau_van"] > 0
