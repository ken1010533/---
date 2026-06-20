# 預覽 mixin，負責右側圖片預覽、外部開啟與檔案類型/大小輔助函式。
import os
import platform
import subprocess
from tkinter import messagebox

from PIL import Image, ImageTk

from UI.constants import 圖片副檔名集合, 影片副檔名集合


class 預覽Mixin:
    def 更新右側預覽(self, event=None):
        # 設定變數或屬性 選中項目 的值。
        選中項目 = self.tree.selection()
        # 判斷條件是否成立：if not 選中項目。
        if not 選中項目:
            # 結束目前函式並回到呼叫端。
            return

        # 設定變數或屬性 項目ID 的值。
        項目ID = 選中項目[0]
        # 取得變數、控制元件或字典中的值。
        路徑 = self.項目路徑對照.get(項目ID)

        # 判斷條件是否成立：if not 路徑 or not os.path.exists(路徑)。
        if not 路徑 or not os.path.exists(路徑):
            # 執行這行程式：self.清空預覽()
            self.清空預覽()
            # 結束目前函式並回到呼叫端。
            return

        # 處理或檢查檔案系統路徑。
        副檔名 = os.path.splitext(路徑)[1].lower()
        # 處理或檢查檔案系統路徑。
        檔名 = os.path.basename(路徑)
        # 設定變數或屬性 大小 的值。
        大小 = self.取得檔案大小MB(路徑)

        # 判斷條件是否成立：if 副檔名 in 圖片副檔名集合。
        if 副檔名 in 圖片副檔名集合:
            # 開始嘗試執行可能會出錯的程式區塊。
            try:
                # 設定變數或屬性 圖片 的值。
                圖片 = Image.open(路徑)
                # 執行這行程式：圖片.thumbnail((280, 280))
                圖片.thumbnail((280, 280))
                # 設定變數或屬性 self.預覽圖片物件 的值。
                self.預覽圖片物件 = ImageTk.PhotoImage(圖片)

                # 更新介面元件或物件的設定值。
                self.預覽圖片標籤.config(image=self.預覽圖片物件, text="")
                # 更新介面元件或物件的設定值。
                self.預覽資訊標籤.config(
                    # 設定變數或屬性 text 的值。
                    text=f"類型：圖片\n檔名：{檔名}\n路徑：{路徑}\n大小：{大小:.2f} MB"
                # 執行這行程式：)
                )
            # 捕捉例外錯誤，避免程式直接中斷。
            except Exception as e:
                # 更新介面元件或物件的設定值。
                self.預覽圖片標籤.config(image="", text="無法預覽此圖片")
                # 更新介面元件或物件的設定值。
                self.預覽資訊標籤.config(text=f"檔案：{路徑}\n錯誤：{e}")
                # 設定變數或屬性 self.預覽圖片物件 的值。
                self.預覽圖片物件 = None

        # 如果前面的條件不成立，改判斷：elif 副檔名 in 影片副檔名集合。
        elif 副檔名 in 影片副檔名集合:
            # 更新介面元件或物件的設定值。
            self.預覽圖片標籤.config(image="", text="🎬 影片檔案\n請使用「外部開啟」預覽")
            # 更新介面元件或物件的設定值。
            self.預覽資訊標籤.config(
                # 設定變數或屬性 text 的值。
                text=f"類型：影片\n檔名：{檔名}\n路徑：{路徑}\n大小：{大小:.2f} MB"
            # 執行這行程式：)
            )
            # 設定變數或屬性 self.預覽圖片物件 的值。
            self.預覽圖片物件 = None

        # 處理前面條件都不符合時的情況。
        else:
            # 更新介面元件或物件的設定值。
            self.預覽圖片標籤.config(image="", text="不支援預覽")
            # 更新介面元件或物件的設定值。
            self.預覽資訊標籤.config(
                # 設定變數或屬性 text 的值。
                text=f"類型：未知\n檔名：{檔名}\n路徑：{路徑}\n大小：{大小:.2f} MB"
            # 執行這行程式：)
            )
            # 設定變數或屬性 self.預覽圖片物件 的值。
            self.預覽圖片物件 = None

    # 定義函式 清空預覽，處理對應的操作流程。
    def 清空預覽(self):
        # 更新介面元件或物件的設定值。
        self.預覽圖片標籤.config(image="", text="請在左側選擇檔案")
        # 更新介面元件或物件的設定值。
        self.預覽資訊標籤.config(text="類型：\n檔名：\n路徑：\n大小：")
        # 設定變數或屬性 self.預覽圖片物件 的值。
        self.預覽圖片物件 = None

    # 定義函式 即時預覽，處理對應的操作流程。
    def 即時預覽(self):
        # 設定變數或屬性 選中項目 的值。
        選中項目 = self.tree.selection()
        # 判斷條件是否成立：if not 選中項目。
        if not 選中項目:
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showinfo("提示", "請先點選要開啟的檔案")
            # 結束目前函式並回到呼叫端。
            return

        # 設定變數或屬性 項目ID 的值。
        項目ID = 選中項目[0]
        # 取得變數、控制元件或字典中的值。
        路徑 = self.項目路徑對照.get(項目ID)

        # 判斷條件是否成立：if not 路徑。
        if not 路徑:
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showinfo("提示", "請選擇實際檔案項目，而不是群組標題")
            # 結束目前函式並回到呼叫端。
            return

        # 判斷條件是否成立：if not os.path.exists(路徑)。
        if not os.path.exists(路徑):
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showerror("錯誤", "檔案不存在")
            # 結束目前函式並回到呼叫端。
            return

        # 開始嘗試執行可能會出錯的程式區塊。
        try:
            # 判斷條件是否成立：if platform.system() == "Windows"。
            if platform.system() == "Windows":
                # 執行這行程式：os.startfile(路徑)
                os.startfile(路徑)
            # 如果前面的條件不成立，改判斷：elif platform.system() == "Darwin"。
            elif platform.system() == "Darwin":
                # 執行這行程式：subprocess.call(["open", 路徑])
                subprocess.call(["open", 路徑])
            # 處理前面條件都不符合時的情況。
            else:
                # 執行這行程式：subprocess.call(["xdg-open", 路徑])
                subprocess.call(["xdg-open", 路徑])
        # 捕捉例外錯誤，避免程式直接中斷。
        except Exception as e:
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showerror("錯誤", f"無法開啟檔案：{e}")

    # =========================
    # 刪除
    # =========================
    def 取得檔案類型(self, 路徑):
        # 處理或檢查檔案系統路徑。
        副檔名 = os.path.splitext(路徑)[1].lower()

        # 判斷條件是否成立：if 副檔名 in 圖片副檔名集合。
        if 副檔名 in 圖片副檔名集合:
            # 回傳這個值給呼叫端。
            return "圖片"
        # 如果前面的條件不成立，改判斷：elif 副檔名 in 影片副檔名集合。
        elif 副檔名 in 影片副檔名集合:
            # 回傳這個值給呼叫端。
            return "影片"
        # 如果前面的條件不成立，改判斷：elif 副檔名。
        elif 副檔名:
            # 回傳這個值給呼叫端。
            return 副檔名.replace(".", "").upper()
        # 處理前面條件都不符合時的情況。
        else:
            # 回傳這個值給呼叫端。
            return "無副檔名"

    # 定義函式 取得檔案大小MB，處理對應的操作流程。
    def 取得檔案大小MB(self, 路徑):
        # 開始嘗試執行可能會出錯的程式區塊。
        try:
            # 回傳這個值給呼叫端。
            return round(os.path.getsize(路徑) / 1024 / 1024, 2)
        # 捕捉例外錯誤，避免程式直接中斷。
        except Exception:
            # 回傳這個值給呼叫端。
            return 0.0


