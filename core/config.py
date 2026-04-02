import json
import os

設定檔 = "config.json"


def 讀取設定():
    if not os.path.exists(設定檔):
        return {}

    with open(設定檔, "r", encoding="utf-8") as f:
        return json.load(f)


def 儲存設定(data):
    with open(設定檔, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)