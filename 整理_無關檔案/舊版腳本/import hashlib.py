# 載入模組：hashlib。
import hashlib

# 定義函式，封裝可重複呼叫的流程：def md5(path)。
def md5(path):
    # 設定變數或屬性的值：h。
    h = hashlib.md5()
    # 使用 with 安全管理資源：with open(path, "rb") as f。
    with open(path, "rb") as f:
        # 開始重複執行流程：while True。
        while True:
            # 設定變數或屬性的值：data。
            data = f.read(1024 * 1024)
            # 判斷條件是否成立：if not data。
            if not data:
                # 跳出目前迴圈。
                break
            # 更新字典或物件中的資料。
            h.update(data)  
    # 回傳結果給呼叫這個函式的地方。
    return h.hexdigest()

# 設定變數或屬性的值：a。
a = r"C:\Users\a\Desktop\your_project\設定.json"
# 設定變數或屬性的值：b。
b = r"C:\Users\a\Desktop\your_project\設定 - 複製.json"

# 在終端機輸出文字訊息。
print(md5(a))
# 在終端機輸出文字訊息。
print(md5(b))
