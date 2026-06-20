# 從其他模組載入需要的功能：from collections import defaultdict。
from collections import defaultdict
# 載入模組：os。
import os
# 從其他模組載入需要的功能：from hash import 計算檔案hash。
from hash import 計算檔案hash

# 定義函式，封裝可重複呼叫的流程：def 快速hash(檔案路徑)。
def 快速hash(檔案路徑):
    # 載入模組：hashlib。
    import hashlib
    # 設定變數或屬性的值：h。
    h = hashlib.md5()
    # 使用 with 安全管理資源：with open(檔案路徑, 'rb') as f。
    with open(檔案路徑, 'rb') as f:
        # 更新字典或物件中的資料。
        h.update(f.read(4096))
    # 回傳結果給呼叫這個函式的地方。
    return h.hexdigest()

# 定義函式，封裝可重複呼叫的流程：def 找出重複檔案(檔案列表, 進度回呼=None)。
def 找出重複檔案(檔案列表, 進度回呼=None):
    # 設定變數或屬性的值：總數。
    總數 = len(檔案列表)
    # 設定變數或屬性的值：已處理。
    已處理 = 0

    # 1️⃣ 檔案大小分組
    # 設定變數或屬性的值：大小字典。
    大小字典 = defaultdict(list)
    # 開始迴圈，逐一處理資料：for 檔案 in 檔案列表。
    for 檔案 in 檔案列表:
        # 開始執行可能發生錯誤的程式區塊。
        try:
            # 處理檔案或資料夾路徑。
            大小 = os.path.getsize(檔案)
            # 將資料加入清單尾端。
            大小字典[大小].append(檔案)
        # 捕捉錯誤並進行後續處理。
        except Exception:
            # 略過本輪剩餘流程，繼續下一輪。
            continue

    # 2️⃣ 快速hash
    # 設定變數或屬性的值：快速字典。
    快速字典 = defaultdict(list)
    # 開始迴圈，逐一處理資料：for 檔案群 in 大小字典.values()。
    for 檔案群 in 大小字典.values():
        # 判斷條件是否成立：if len(檔案群) < 2。
        if len(檔案群) < 2:
            # 略過本輪剩餘流程，繼續下一輪。
            continue

        # 開始迴圈，逐一處理資料：for 檔案 in 檔案群。
        for 檔案 in 檔案群:
            # 開始執行可能發生錯誤的程式區塊。
            try:
                # 設定變數或屬性的值：h。
                h = 快速hash(檔案)
                # 將資料加入清單尾端。
                快速字典[h].append(檔案)
            # 捕捉錯誤並進行後續處理。
            except Exception:
                # 執行這行程式：pass
                pass

            # 設定變數或屬性的值：已處理 +。
            已處理 += 1
            # 判斷條件是否成立：if 進度回呼。
            if 進度回呼:
                # 執行這行程式：進度回呼(已處理, 總數)
                進度回呼(已處理, 總數)

    # 3️⃣ 完整hash（只針對可疑）
    # 設定變數或屬性的值：最終字典。
    最終字典 = defaultdict(list)
    # 開始迴圈，逐一處理資料：for 檔案群 in 快速字典.values()。
    for 檔案群 in 快速字典.values():
        # 判斷條件是否成立：if len(檔案群) < 2。
        if len(檔案群) < 2:
            # 略過本輪剩餘流程，繼續下一輪。
            continue

        # 開始迴圈，逐一處理資料：for 檔案 in 檔案群。
        for 檔案 in 檔案群:
            # 開始執行可能發生錯誤的程式區塊。
            try:
                # 設定變數或屬性的值：h。
                h = 計算檔案hash(檔案)
                # 將資料加入清單尾端。
                最終字典[h].append(檔案)
            # 捕捉錯誤並進行後續處理。
            except Exception:
                # 執行這行程式：pass
                pass

    # 回傳結果給呼叫這個函式的地方。
    return [v for v in 最終字典.values() if len(v) > 1]
