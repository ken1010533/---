# 載入模組：hashlib。
import hashlib
# 從其他模組載入需要的功能：from concurrent.futures import ThreadPoolExecutor。
from concurrent.futures import ThreadPoolExecutor

# 定義函式，封裝可重複呼叫的流程：def 計算檔案hash(檔案路徑)。
def 計算檔案hash(檔案路徑):
    # 設定變數或屬性的值：h。
    h = hashlib.md5()
    # 使用 with 安全管理資源：with open(檔案路徑, 'rb') as f。
    with open(檔案路徑, 'rb') as f:
        # 開始迴圈，逐一處理資料：for 區塊 in iter(lambda: f.read(8192), b'')。
        for 區塊 in iter(lambda: f.read(8192), b''):
            # 更新字典或物件中的資料。
            h.update(區塊)
    # 回傳結果給呼叫這個函式的地方。
    return h.hexdigest()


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


# 定義函式，封裝可重複呼叫的流程：def 平行hash(檔案列表)。
def 平行hash(檔案列表):
    # 使用 with 安全管理資源：with ThreadPoolExecutor(max_workers=8) as executor。
    with ThreadPoolExecutor(max_workers=8) as executor:
        # 回傳結果給呼叫這個函式的地方。
        return list(executor.map(快速hash, 檔案列表))
