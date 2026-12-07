import json
import os
import uuid
from datetime import datetime, timezone

FIELDS = ("id", "ma_bai_tap", "nhom", "ten_file", "k", "w", "fingerprints", "so_dong", "ngay_nop")
SKELETON_FIELDS = ("id", "ma_bai_tap", "ten_file", "k", "w", "hashes", "ngay_nop")


def make_document(ma_bai_tap, nhom, ten_file, k, w, fingerprints, so_dong):
    return {
        "id": uuid.uuid4().hex,
        "ma_bai_tap": ma_bai_tap,
        "nhom": nhom,
        "ten_file": ten_file,
        "k": k,
        "w": w,
        "fingerprints": [
            {"hash": format(fp["hash"], "016x"), "start_line": fp["start_line"], "end_line": fp["end_line"]}
            for fp in fingerprints
        ],
        "so_dong": so_dong,
        "ngay_nop": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def make_skeleton(ma_bai_tap, ten_file, k, w, fingerprints):
    return {
        "id": ma_bai_tap,
        "ma_bai_tap": ma_bai_tap,
        "ten_file": ten_file,
        "k": k,
        "w": w,
        "hashes": sorted(set(format(fp["hash"], "016x") for fp in fingerprints)),
        "ngay_nop": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def _clean(doc, fields=FIELDS):
    return {key: doc[key] for key in fields}


class LocalStorage:
    kind = "local"

    def __init__(self, folder="data_local"):
        self.folder = folder
        os.makedirs(folder, exist_ok=True)

    def ping(self):
        return os.path.isdir(self.folder)

    def _path(self, ma_bai_tap):
        return os.path.join(self.folder, f"{ma_bai_tap}.json")

    def list_by_assignment(self, ma_bai_tap):
        path = self._path(ma_bai_tap)
        if not os.path.exists(path):
            return []
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    def save(self, doc):
        docs = self.list_by_assignment(doc["ma_bai_tap"])
        docs.append(_clean(doc))
        with open(self._path(doc["ma_bai_tap"]), "w", encoding="utf-8") as f:
            json.dump(docs, f, ensure_ascii=False)

    def _skeleton_path(self, ma_bai_tap):
        return os.path.join(self.folder, "ma_khung", f"{ma_bai_tap}.json")

    def get_skeleton(self, ma_bai_tap):
        path = self._skeleton_path(ma_bai_tap)
        if not os.path.exists(path):
            return None
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    def save_skeleton(self, doc):
        os.makedirs(os.path.join(self.folder, "ma_khung"), exist_ok=True)
        with open(self._skeleton_path(doc["ma_bai_tap"]), "w", encoding="utf-8") as f:
            json.dump(_clean(doc, SKELETON_FIELDS), f, ensure_ascii=False)


class CosmosStorage:
    kind = "cosmos"

    def __init__(self, endpoint, key):
        from azure.cosmos import CosmosClient, PartitionKey

        client = CosmosClient(endpoint, credential=key)
        database = client.create_database_if_not_exists("clonedb")
        self.container = database.create_container_if_not_exists(
            id="submissions", partition_key=PartitionKey(path="/ma_bai_tap")
        )
        self.skeletons = database.create_container_if_not_exists(
            id="skeletons", partition_key=PartitionKey(path="/ma_bai_tap")
        )

    def ping(self):
        self.container.read()
        return True

    def list_by_assignment(self, ma_bai_tap):
        items = self.container.query_items(
            query="SELECT * FROM c WHERE c.ma_bai_tap = @ma",
            parameters=[{"name": "@ma", "value": ma_bai_tap}],
            partition_key=ma_bai_tap,
        )
        return [_clean(item) for item in items]

    def save(self, doc):
        self.container.create_item(_clean(doc))

    def get_skeleton(self, ma_bai_tap):
        from azure.cosmos.exceptions import CosmosResourceNotFoundError

        try:
            item = self.skeletons.read_item(item=ma_bai_tap, partition_key=ma_bai_tap)
        except CosmosResourceNotFoundError:
            return None
        return _clean(item, SKELETON_FIELDS)

    def save_skeleton(self, doc):
        self.skeletons.upsert_item(_clean(doc, SKELETON_FIELDS))


class StorageUnavailable(Exception):
    pass


class MongoStorage:
    kind = "mongodb"

    def __init__(self, uri, client=None):
        self.uri = uri
        self.client = client
        self.container = None
        self.skeletons = None

    def _run(self, action):
        from pymongo.errors import PyMongoError

        try:
            if self.container is None:
                self._connect()
            return action()
        except PyMongoError as error:
            raise StorageUnavailable(type(error).__name__) from error

    def _connect(self):
        if self.client is None:
            from pymongo import MongoClient

            self.client = MongoClient(self.uri, serverSelectionTimeoutMS=5000)
        database = self.client["clonedb"]
        database["submissions"].create_index("ma_bai_tap")
        database["skeletons"].create_index("ma_bai_tap", unique=True)
        self.container = database["submissions"]
        self.skeletons = database["skeletons"]

    def ping(self):
        return self._run(lambda: bool(self.client.admin.command("ping")))

    def list_by_assignment(self, ma_bai_tap):
        items = self._run(lambda: list(self.container.find({"ma_bai_tap": ma_bai_tap}, {"_id": 0})))
        return [_clean(item) for item in items]

    def save(self, doc):
        self._run(lambda: self.container.insert_one(_clean(doc)))

    def get_skeleton(self, ma_bai_tap):
        item = self._run(lambda: self.skeletons.find_one({"ma_bai_tap": ma_bai_tap}, {"_id": 0}))
        if item is None:
            return None
        return _clean(item, SKELETON_FIELDS)

    def save_skeleton(self, doc):
        self._run(lambda: self.skeletons.replace_one(
            {"ma_bai_tap": doc["ma_bai_tap"]}, _clean(doc, SKELETON_FIELDS), upsert=True))


def get_storage():
    uri = os.environ.get("MONGODB_URI")
    if uri:
        return MongoStorage(uri)
    endpoint = os.environ.get("COSMOS_ENDPOINT")
    key = os.environ.get("COSMOS_KEY")
    if endpoint and key:
        return CosmosStorage(endpoint, key)
    return LocalStorage()
