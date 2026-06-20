# 載入 json 模組，用來讀寫 JSON 格式設定檔。
import json
# 載入 os 模組，用來檢查設定檔是否存在。
import os

# 指定設定檔的檔名，後續讀取與儲存都使用這個檔案。
設定檔 = "config.json"


# 定義讀取設定的函式，回傳設定資料字典。
def 讀取設定():
# 如果設定檔不存在，就回傳空字典，讓程式使用預設值。
    if not os.path.exists(設定檔):
# 回傳空設定，避免因為找不到檔案而中斷。
        return {}

# 以 UTF-8 編碼開啟設定檔，確保中文內容可以正確讀取。
    with open(設定檔, "r", encoding="utf-8") as f:
# 將 JSON 檔案內容解析成 Python 字典並回傳。
        return json.load(f)


# 定義儲存設定的函式，接收要寫入的資料字典。
def 儲存設定(data):
# 以 UTF-8 編碼開啟設定檔進行寫入。
    with open(設定檔, "w", encoding="utf-8") as f:
# 將設定資料寫成易讀的 JSON，並保留中文不轉成跳脫字元。
        json.dump(data, f, ensure_ascii=False, indent=4)
