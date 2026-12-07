import json
import os
import uuid
from datetime import datetime, timezone

FIELDS = ("id", "ma_bai_tap", "nhom", "ten_file", "k", "w", "fingerprints", "so_dong", "ngay_nop")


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


def _clean(doc):
    return {key: doc[key] for key in FIELDS}


class LocalStorage:
    kind = "local"

    def __init__(self, folder="data_local"):
        self.folder = folder
        os.makedirs(folder, exist_ok=True)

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


class CosmosStorage:
    kind = "cosmos"

    def __init__(self, endpoint, key):
        from azure.cosmos import CosmosClient, PartitionKey

        client = CosmosClient(endpoint, credential=key)
        database = client.create_database_if_not_exists("clonedb")
        self.container = database.create_container_if_not_exists(
            id="submissions", partition_key=PartitionKey(path="/ma_bai_tap")
        )

    def list_by_assignment(self, ma_bai_tap):
        items = self.container.query_items(
            query="SELECT * FROM c WHERE c.ma_bai_tap = @ma",
            parameters=[{"name": "@ma", "value": ma_bai_tap}],
            partition_key=ma_bai_tap,
        )
        return [_clean(item) for item in items]

    def save(self, doc):
        self.container.create_item(_clean(doc))


def get_storage():
    endpoint = os.environ.get("COSMOS_ENDPOINT")
    key = os.environ.get("COSMOS_KEY")
    if endpoint and key:
        return CosmosStorage(endpoint, key)
    return LocalStorage()
