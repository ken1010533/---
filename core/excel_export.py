# 從 openpyxl 載入 Workbook，用來建立 Excel 活頁簿。
from openpyxl import Workbook
# 載入 PatternFill，用來設定 Excel 列的背景顏色。
from openpyxl.styles import PatternFill
# 載入 os 模組，用來處理路徑與取得檔案大小。
import os
# 載入 subprocess 模組，用來在非 Windows 系統開啟檔案。
import subprocess
# 載入 platform 模組，用來判斷目前作業系統。
import platform


# 定義函式：把重複檔案資料輸出成 Excel 檔案。
def 輸出Excel(重複資料, 輸出檔="重複檔案.xlsx"):
# 建立新的 Excel 活頁簿。
    wb = Workbook()
# 取得預設工作表。
    ws = wb.active
# 將工作表名稱改成「重複檔案」。
    ws.title = "重複檔案"

# 如果沒有重複資料，就印出提示並停止輸出。
    if not 重複資料:
# 在終端機顯示沒有資料。
        print("沒有重複資料")
# 結束函式。
        return

# 寫入 Excel 表頭列。
    ws.append(["群組ID", "檔案路徑", "檔案大小(MB)", "所在資料夾"])

# 建立淡黃色填色，用於偶數群組的列。
    顏色 = PatternFill(start_color="FFFFCC", end_color="FFFFCC", fill_type="solid")

# 從第 1 組開始編號。
    群組ID = 1

# 逐一處理每一組重複檔案。
    for 群組 in 重複資料:
# 逐一處理該組中的每個檔案。
        for 檔案 in 群組:
# 用 try 保護個別檔案，避免路徑失效時中斷整個輸出。
            try:
# 將檔案路徑轉成絕對且正規化的路徑。
                路徑 = os.path.normpath(os.path.abspath(檔案))
# 取得檔案大小並換算成 MB，四捨五入到小數第二位。
                大小MB = round(os.path.getsize(路徑) / 1024 / 1024, 2)
# 取得檔案所在資料夾。
                資料夾 = os.path.dirname(路徑)

# 將目前檔案資料新增為 Excel 的一列。
                ws.append([群組ID, 路徑, 大小MB, 資料夾])

# 取得剛新增資料所在的列號。
                row = ws.max_row

# 取得「所在資料夾」欄位的儲存格。
                cell = ws.cell(row=row, column=4)
# 將資料夾欄位設定成可點擊的超連結。
                cell.hyperlink = 資料夾
# 顯示的文字仍然是資料夾路徑。
                cell.value = 資料夾
# 套用 Excel 的超連結樣式。
                cell.style = "Hyperlink"

# 偶數群組套用淡黃色底色，方便視覺區分。
                if 群組ID % 2 == 0:
# 逐一處理目前列的所有儲存格。
                    for c in ws[row]:
# 對儲存格套用淡黃色填色。
                        c.fill = 顏色

# 如果處理某個檔案失敗，就略過該檔案。
            except:
# 繼續處理下一個檔案。
                continue

# 完成一整組後，群組 ID 加 1。
        群組ID += 1

    # 自動欄寬
# 逐一計算每一欄需要的欄寬。
    for col in ws.columns:
# 記錄目前欄位中最長文字的長度。
        max_len = 0
# 取得欄位代號，例如 A、B、C。
        letter = col[0].column_letter

# 逐一檢查該欄每個儲存格。
        for cell in col:
# 如果儲存格有內容，就拿來計算長度。
            if cell.value:
# 更新目前欄位最大字串長度。
                max_len = max(max_len, len(str(cell.value)))

# 將欄寬設定為最大長度加上一點留白。
        ws.column_dimensions[letter].width = max_len + 2

# 凍結第一列，讓捲動時表頭仍保留在上方。
    ws.freeze_panes = "A2"

# 將活頁簿儲存成指定檔案。
    wb.save(輸出檔)
# 在終端機顯示輸出完成訊息。
    print(f"Excel已輸出：{輸出檔}")

# 匯出完成後自動開啟 Excel 檔案。
    開啟檔案(輸出檔)


# 定義函式：依不同作業系統開啟指定檔案。
def 開啟檔案(路徑):
# 取得目前作業系統名稱。
    系統 = platform.system()

# 如果是 Windows，就使用 os.startfile 開啟檔案。
    if 系統 == "Windows":
# 使用系統預設程式開啟檔案。
        os.startfile(路徑)
# 如果是 macOS，就呼叫 open 指令。
    elif 系統 == "Darwin":
# 使用 macOS 的 open 指令開啟檔案。
        subprocess.call(["open", 路徑])
# 其他系統通常是 Linux，就呼叫 xdg-open。
    else:
# 使用 Linux 桌面環境常見的 xdg-open 開啟檔案。
        subprocess.call(["xdg-open", 路徑])
