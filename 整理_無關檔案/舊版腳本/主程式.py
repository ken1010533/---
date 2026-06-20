# 從其他模組載入需要的功能：from 檔案掃描 import 掃描資料夾。
from 檔案掃描 import 掃描資料夾
# 從其他模組載入需要的功能：from core.duplicate_finder import 找出重複檔案。
from core.duplicate_finder import 找出重複檔案
# 從其他模組載入需要的功能：from core.excel_export import 輸出Excel。
from core.excel_export import 輸出Excel
# 從其他模組載入需要的功能：from tkinter import filedialog, Tk。
from tkinter import filedialog, Tk
# 從其他模組載入需要的功能：from 自動更新 import 檢查更新。
from 自動更新 import 檢查更新
# 定義函式，封裝可重複呼叫的流程：def 顯示進度(目前, 總數)。
def 顯示進度(目前, 總數):
    # 設定變數或屬性的值：百分比。
    百分比 = (目前 / 總數) * 100
    # 在終端機輸出文字訊息。
    print(f"\r比對進度: {目前}/{總數} ({百分比:.2f}%)", end="", flush=True)
 
 
# 定義函式，封裝可重複呼叫的流程：def 選擇多資料夾()。
def 選擇多資料夾():
    # 設定變數或屬性的值：root。
    root = Tk()
    # 執行這行程式：root.withdraw()
    root.withdraw()

    # 設定變數或屬性的值：路徑列表。
    路徑列表 = []

    # 開始重複執行流程：while True。
    while True:
        # 設定變數或屬性的值：路徑。
        路徑 = filedialog.askdirectory(title="選擇資料夾（取消結束）")
        # 判斷條件是否成立：if not 路徑。
        if not 路徑:
            # 跳出目前迴圈。
            break
        # 將資料加入清單尾端。
        路徑列表.append(路徑)

    # 回傳結果給呼叫這個函式的地方。
    return 路徑列表


# 定義函式，封裝可重複呼叫的流程：def 主程式()。
def 主程式():
    # 設定變數或屬性的值：路徑列表。
    路徑列表 = 選擇多資料夾()

    # 判斷條件是否成立：if not 路徑列表。
    if not 路徑列表:
        # 在終端機輸出文字訊息。
        print("未選擇任何資料夾")
        # 結束目前函式。
        return

    # 在終端機輸出文字訊息。
    print("選擇的資料夾：")
    # 開始迴圈，逐一處理資料：for p in 路徑列表。
    for p in 路徑列表:
        # 在終端機輸出文字訊息。
        print(p)

    # 設定變數或屬性的值：全部檔案。
    全部檔案 = [] 

    # 在終端機輸出文字訊息。
    print("掃描中...")
    # 開始迴圈，逐一處理資料：for 路徑 in 路徑列表。
    for 路徑 in 路徑列表:
        # 設定變數或屬性的值：檔案列表。
        檔案列表 = 掃描資料夾(路徑)
        # 執行這行程式：全部檔案.extend(檔案列表)
        全部檔案.extend(檔案列表)

    # 在終端機輸出文字訊息。
    print(f"共找到 {len(全部檔案)} 個檔案")

    # 在終端機輸出文字訊息。
    print("比對中（Hash）...")
    # 設定變數或屬性的值：重複結果。
    重複結果 = 找出重複檔案(全部檔案, 顯示進度)

    # 在終端機輸出文字訊息。
    print("\n完成")

    # 執行這行程式：輸出Excel(重複結果)
    輸出Excel(重複結果)


# 判斷此檔案是否被直接執行。
if __name__ == "__main__":
    # 執行這行程式：檢查更新()
    檢查更新()
    # 執行這行程式：主程式()
    主程式()
