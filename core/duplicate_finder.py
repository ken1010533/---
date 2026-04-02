# core/duplicate_finder.py
import os
from PIL import Image
import imagehash
from openpyxl import Workbook
from openpyxl.styles import PatternFill
import subprocess
import platform


def 找出重複圖片(資料夾路徑, hash大小=8):
    """
    回傳格式：[
        ["檔案1", "檔案2", "檔案3"],  # 第一組重複
        ["檔案4", "檔案5"],           # 第二組重複
        ...
    ]
    """
    if not os.path.exists(資料夾路徑):
        return []

    hash_dict = {}

    for root, dirs, files in os.walk(資料夾路徑):
        for file in files:
            if not file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
                continue

            完整路徑 = os.path.join(root, file)
            try:
                img = Image.open(完整路徑)
                phash = str(imagehash.phash(img, hash_size=hash大小))
                if phash not in hash_dict:
                    hash_dict[phash] = []
                hash_dict[phash].append(完整路徑)
            except Exception:
                continue

    # 過濾出有重複的組（至少兩個檔案），並只保留路徑列表
    重複組 = [路徑列表 for phash, 路徑列表 in hash_dict.items() if len(路徑列表) >= 2]
    return 重複組


def 輸出Excel(重複資料, 輸出檔="重複檔案.xlsx"):
    """
    將重複檔案列表輸出成 Excel 檔案
    
    重複資料格式：[
        ["檔案1", "檔案2", "檔案3"],
        ["檔案4", "檔案5"],
        ...
    ]
    """
    wb = Workbook()
    ws = wb.active
    ws.title = "重複檔案"

    if not 重複資料:
        print("沒有重複資料可輸出")
        return

    # 標題
    ws.append(["群組ID", "檔案路徑", "檔案大小(KB)", "所在資料夾"])

    顏色 = PatternFill(start_color="FFFFCC", end_color="FFFFCC", fill_type="solid")

    群組ID = 1

    for 路徑列表 in 重複資料:
        for 檔案 in 路徑列表:
            try:
                大小 = os.path.getsize(檔案) // 1024
                資料夾 = os.path.dirname(檔案)

                ws.append([群組ID, 檔案, 大小, 資料夾])

                # 取得剛新增的列號
                new_row = ws.max_row

                # 第4欄（所在資料夾欄位）加入超連結
                資料夾儲存格 = ws.cell(row=new_row, column=4)
                資料夾儲存格.hyperlink = 資料夾
                資料夾儲存格.value = 資料夾
                資料夾儲存格.style = "Hyperlink"

                # 偶數群組加顏色
                if 群組ID % 2 == 0:
                    for cell in ws[ws.max_row]:
                        cell.fill = 顏色

            except Exception as e:
                print(f"處理檔案失敗 {檔案}: {e}")
                continue

        群組ID += 1

    # 自動欄寬
    for col in ws.columns:
        max_len = 0
        col_letter = col[0].column_letter
        for cell in col:
            if cell.value:
                max_len = max(max_len, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = max_len + 2

    # 凍結標題列
    ws.freeze_panes = "A2"

    wb.save(輸出檔)
    print(f"Excel已輸出：{輸出檔}")

    # 自動開啟
    開啟檔案(輸出檔)


def 開啟檔案(路徑):
    """跨平台開啟檔案"""
    系統 = platform.system()

    if 系統 == "Windows":
        os.startfile(路徑)
    elif 系統 == "Darwin":
        subprocess.call(["open", 路徑])
    else:
        subprocess.call(["xdg-open", 路徑])