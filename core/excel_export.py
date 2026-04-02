# core/excel_export.py
from openpyxl import Workbook
from openpyxl.styles import PatternFill
import os
import subprocess
import platform

def 輸出Excel(重複資料, 輸出檔="重複檔案.xlsx"):
   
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

    for 群組 in 重複資料:
        for 檔案 in 群組:
            try:
                大小 = os.path.getsize(檔案) // 1024
                資料夾 = os.path.dirname(檔案)

                ws.append([群組ID, 檔案, 大小, 資料夾])

                # 取得剛新增的列號
                new_row = ws.max_row

                # 第4欄（所在資料夾欄位）加入超連結
                資料夾儲存格 = ws.cell(row=new_row, column=4)
                資料夾儲存格.hyperlink = 資料夾
                資料夾儲存格.value = 資料夾  # 顯示文字為資料夾路徑
                資料夾儲存格.style = "Hyperlink"  # 套用超連結樣式

                # 偶數群組加顏色
                if 群組ID % 2 == 0:
                    for cell in ws[ws.max_row]:
                        cell.fill = 顏色

            except Exception:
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
    系統 = platform.system()

    if 系統 == "Windows":
        os.startfile(路徑)
    elif 系統 == "Darwin":
        subprocess.call(["open", 路徑])
    else:
        subprocess.call(["xdg-open", 路徑])