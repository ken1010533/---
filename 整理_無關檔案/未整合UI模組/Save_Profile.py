# 載入模組：json。
import json
# 載入模組：os。
import os

# 設定變數或屬性的值：設定檔案。
設定檔案 = "設定.json"

# 讀取設定
def 讀取設定():
    # 判斷條件是否成立：if not os.path.exists(設定檔案)。
    if not os.path.exists(設定檔案):
        # 回傳結果給呼叫這個函式的地方。
        return {}  # 檔案不存在時回傳空字典
    # 開始執行可能發生錯誤的程式區塊。
    try:
        # 使用 with 安全管理資源：with open(設定檔案, "r", encoding="utf-8") as f。
        with open(設定檔案, "r", encoding="utf-8") as f:
            # 回傳結果給呼叫這個函式的地方。
            return json.load(f)
    # 捕捉錯誤並進行後續處理。
    except json.JSONDecodeError:
        # 回傳結果給呼叫這個函式的地方。
        return {}  # JSON 解析失敗時回傳空字典

# 寫入設定
def 寫入設定(**kwargs):
    # 設定變數或屬性的值：設定。
    設定 = 讀取設定()
    # 更新字典或物件中的資料。
    設定.update(kwargs)
    # 使用 with 安全管理資源：with open(設定檔案, "w", encoding="utf-8") as f。
    with open(設定檔案, "w", encoding="utf-8") as f:
        # 處理 JSON 格式資料。
        json.dump(設定, f, ensure_ascii=False, indent=4)
