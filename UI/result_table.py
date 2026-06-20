# 結果表格 mixin，負責顯示掃描結果、勾選狀態、上次結果與摘要統計。
import json
import os
from tkinter import messagebox


class 結果表格Mixin:
    def 顯示結果(self, 重複組):
        # 執行這行程式：self.掃描結束()
        self.掃描結束()

        # 判斷條件是否成立：if not 重複組。
        if not 重複組:
            # 更新介面元件或物件的設定值。
            self.狀態標籤.config(text="沒有發現重複檔案", foreground="green")
            # 更新介面元件或物件的設定值。
            self.結果摘要標籤.config(text="本次掃描沒有發現重複檔案")
            # 更新介面元件或物件的設定值。
            self.進度文字標籤.config(text="掃描完成：沒有發現重複檔案")
            # 執行這行程式：self.更新結果摘要()
            self.更新結果摘要()
            # 結束目前函式並回到呼叫端。
            return

        # 設定變數或屬性 總可刪除數 的值。
        總可刪除數 = 0

        # 開始迴圈，逐一處理：for 索引, 路徑列表 in enumerate(重複組, start=1)。
        for 索引, 路徑列表 in enumerate(重複組, start=1):
            # 把資料插入到介面列表或資料結構中。
            父項目 = self.tree.insert(
                # 執行這行程式："",
                "",
                # 執行這行程式："end",
                "end",
                # 設定變數或屬性 text 的值。
                text=f"群組 {索引}",
                # 設定變數或屬性 open 的值。
                open=True,
                # 設定變數或屬性 values 的值。
                values=("", "", "", "保留第 1 個，以下是可刪除項目", "")
            # 執行這行程式：)
            )

            # 開始迴圈，逐一處理：for 路徑 in 路徑列表[1:]。
            for 路徑 in 路徑列表[1:]:
                # 處理或檢查檔案系統路徑。
                正規路徑 = os.path.normpath(os.path.abspath(路徑))
                # 處理或檢查檔案系統路徑。
                檔名 = os.path.basename(正規路徑)
                # 設定變數或屬性 大小 的值。
                大小 = self.取得檔案大小MB(正規路徑)
                # 設定變數或屬性 類型 的值。
                類型 = self.取得檔案類型(正規路徑)

                # 把資料插入到介面列表或資料結構中。
                子項目 = self.tree.insert(
                    # 執行這行程式：父項目,
                    父項目,
                    # 執行這行程式："end",
                    "end",
                    # 設定變數或屬性 values 的值。
                    values=("☐", 類型, 檔名, 正規路徑, f"{大小:.2f}")
                # 執行這行程式：)
                )

                # 設定變數或屬性 self.項目路徑對照[子項目] 的值。
                self.項目路徑對照[子項目] = 正規路徑
                # 設定變數或屬性 總可刪除數 + 的值。
                總可刪除數 += 1

        # 更新介面元件或物件的設定值。
        self.狀態標籤.config(
            # 設定變數或屬性 text 的值。
            text=f"找到 {len(重複組)} 組重複，共 {總可刪除數} 個可刪除檔案",
            # 設定變數或屬性 foreground 的值。
            foreground="black"
        # 執行這行程式：)
        )
        # 更新介面元件或物件的設定值。
        self.結果摘要標籤.config(
            # 設定變數或屬性 text 的值。
            text=f"掃描完成：共 {len(重複組)} 組重複，{總可刪除數} 個可刪除項目"
        # 執行這行程式：)
        )
        # 設定變數或屬性 self.進度條["value"] 的值。
        self.進度條["value"] = 100
        # 更新介面元件或物件的設定值。
        self.進度文字標籤.config(text="掃描完成")
        # 執行這行程式：self.儲存掃描結果(重複組)
        self.儲存掃描結果(重複組)
        # 執行這行程式：self.更新結果摘要()
        self.更新結果摘要()
        # 執行這行程式：self.更新勾選摘要()
        self.更新勾選摘要()

    def 儲存掃描結果(self, 重複組):
        # 設定變數或屬性 可刪除路徑 的值。
        可刪除路徑 = []
        # 開始迴圈，逐一處理：for 組 in 重複組。
        for 組 in 重複組:
            # 判斷條件是否成立：if len(組) > 1。
            if len(組) > 1:
                # 開始迴圈，逐一處理：for 路徑 in 組[1:]。
                for 路徑 in 組[1:]:
                    # 把新資料加入清單尾端。
                    可刪除路徑.append(os.path.normpath(os.path.abspath(路徑)))

        # 使用 with 管理資源生命週期：with open("last_scan_result.json", "w", encoding="utf-8") as f。
        with open("last_scan_result.json", "w", encoding="utf-8") as f:
            # 讀取或寫入 JSON 格式資料。
            json.dump(可刪除路徑, f, ensure_ascii=False, indent=4)

    # 定義函式 開啟上次結果，處理對應的操作流程。
    def 開啟上次結果(self):
        # 判斷條件是否成立：if not os.path.exists("last_scan_result.json")。
        if not os.path.exists("last_scan_result.json"):
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showinfo("提示", "沒有上一次的掃描結果")
            # 結束目前函式並回到呼叫端。
            return

        # 開始嘗試執行可能會出錯的程式區塊。
        try:
            # 使用 with 管理資源生命週期：with open("last_scan_result.json", "r", encoding="utf-8") as f。
            with open("last_scan_result.json", "r", encoding="utf-8") as f:
                # 讀取或寫入 JSON 格式資料。
                路徑列表 = json.load(f)
        # 捕捉例外錯誤，避免程式直接中斷。
        except Exception as e:
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showerror("錯誤", f"讀取上次結果失敗：{e}")
            # 結束目前函式並回到呼叫端。
            return

        # 判斷條件是否成立：if not 路徑列表。
        if not 路徑列表:
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showinfo("提示", "上一次掃描結果為空")
            # 結束目前函式並回到呼叫端。
            return

        # 執行這行程式：self.清空列表()
        self.清空列表()

        # 把資料插入到介面列表或資料結構中。
        父項目 = self.tree.insert(
            # 執行這行程式："",
            "",
            # 執行這行程式："end",
            "end",
            # 設定變數或屬性 text 的值。
            text="上次結果",
            # 設定變數或屬性 open 的值。
            open=True,
            # 設定變數或屬性 values 的值。
            values=("", "", "", "以下為上次掃描留下的可刪除項目", "")
        # 執行這行程式：)
        )

        # 設定變數或屬性 載入數量 的值。
        載入數量 = 0
        # 開始迴圈，逐一處理：for 路徑 in 路徑列表。
        for 路徑 in 路徑列表:
            # 處理或檢查檔案系統路徑。
            正規路徑 = os.path.normpath(os.path.abspath(路徑))
            # 判斷條件是否成立：if os.path.exists(正規路徑)。
            if os.path.exists(正規路徑):
                # 處理或檢查檔案系統路徑。
                檔名 = os.path.basename(正規路徑)
                # 設定變數或屬性 大小 的值。
                大小 = self.取得檔案大小MB(正規路徑)
                # 設定變數或屬性 類型 的值。
                類型 = self.取得檔案類型(正規路徑)

                # 把資料插入到介面列表或資料結構中。
                子項目 = self.tree.insert(
                    # 執行這行程式：父項目,
                    父項目,
                    # 執行這行程式："end",
                    "end",
                    # 設定變數或屬性 values 的值。
                    values=("☐", 類型, 檔名, 正規路徑, f"{大小:.2f}")
                # 執行這行程式：)
                )

                # 設定變數或屬性 self.項目路徑對照[子項目] 的值。
                self.項目路徑對照[子項目] = 正規路徑
                # 設定變數或屬性 載入數量 + 的值。
                載入數量 += 1

        # 執行這行程式：self.清空預覽()
        self.清空預覽()
        # 設定變數或屬性 self.進度條["value"] 的值。
        self.進度條["value"] = 0
        # 更新介面元件或物件的設定值。
        self.進度文字標籤.config(text="已載入上次結果")
        # 更新介面元件或物件的設定值。
        self.狀態標籤.config(text=f"已載入上次掃描結果，共 {載入數量} 個檔案", foreground="black")
        # 更新介面元件或物件的設定值。
        self.結果摘要標籤.config(text=f"已載入上次掃描結果：{載入數量} 個檔案")
        # 執行這行程式：self.更新結果摘要()
        self.更新結果摘要()
        # 執行這行程式：self.更新勾選摘要()
        self.更新勾選摘要()

    # =========================
    # Treeview 操作
    # =========================
    def 點擊樹狀表格(self, event):
        # 設定變數或屬性 區域 的值。
        區域 = self.tree.identify("region", event.x, event.y)
        # 設定變數或屬性 欄位 的值。
        欄位 = self.tree.identify_column(event.x)
        # 設定變數或屬性 項目 的值。
        項目 = self.tree.identify_row(event.y)

        # 判斷條件是否成立：if not 項目。
        if not 項目:
            # 結束目前函式並回到呼叫端。
            return

        # 判斷條件是否成立：if 區域 == "cell" and 欄位 == "#1"。
        if 區域 == "cell" and 欄位 == "#1":
            # 判斷條件是否成立：if 項目 in self.項目路徑對照。
            if 項目 in self.項目路徑對照:
                # 執行這行程式：self.切換勾選狀態(項目)
                self.切換勾選狀態(項目)
                # 回傳這個值給呼叫端。
                return "break"

    # 定義函式 切換勾選狀態，處理對應的操作流程。
    def 切換勾選狀態(self, 項目):
        # 設定變數或屬性 值 的值。
        值 = list(self.tree.item(項目, "values"))
        # 判斷條件是否成立：if not 值。
        if not 值:
            # 結束目前函式並回到呼叫端。
            return
        # 設定變數或屬性 值[0] 的值。
        值[0] = "☑" if 值[0] == "☐" else "☐"
        # 設定變數或屬性 self.tree.item(項目, values 的值。
        self.tree.item(項目, values=值)
        # 執行這行程式：self.更新勾選摘要()
        self.更新勾選摘要()

    # 定義函式 全部勾選，處理對應的操作流程。
    def 全部勾選(self):
        # 開始迴圈，逐一處理：for 項目 in list(self.項目路徑對照.keys())。
        for 項目 in list(self.項目路徑對照.keys()):
            # 設定變數或屬性 值 的值。
            值 = list(self.tree.item(項目, "values"))
            # 判斷條件是否成立：if 值。
            if 值:
                # 設定變數或屬性 值[0] 的值。
                值[0] = "☑"
                # 設定變數或屬性 self.tree.item(項目, values 的值。
                self.tree.item(項目, values=值)
        # 執行這行程式：self.更新勾選摘要()
        self.更新勾選摘要()

    # 定義函式 全部取消勾選，處理對應的操作流程。
    def 全部取消勾選(self):
        # 開始迴圈，逐一處理：for 項目 in list(self.項目路徑對照.keys())。
        for 項目 in list(self.項目路徑對照.keys()):
            # 設定變數或屬性 值 的值。
            值 = list(self.tree.item(項目, "values"))
            # 判斷條件是否成立：if 值。
            if 值:
                # 設定變數或屬性 值[0] 的值。
                值[0] = "☐"
                # 設定變數或屬性 self.tree.item(項目, values 的值。
                self.tree.item(項目, values=值)
        # 執行這行程式：self.更新勾選摘要()
        self.更新勾選摘要()

    # 定義函式 取得已勾選項目，處理對應的操作流程。
    def 取得已勾選項目(self):
        # 設定變數或屬性 已勾選 的值。
        已勾選 = []
        # 開始迴圈，逐一處理：for 項目, 路徑 in self.項目路徑對照.items()。
        for 項目, 路徑 in self.項目路徑對照.items():
            # 設定變數或屬性 值 的值。
            值 = self.tree.item(項目, "values")
            # 判斷條件是否成立：if 值 and 值[0] == "☑"。
            if 值 and 值[0] == "☑":
                # 把新資料加入清單尾端。
                已勾選.append((項目, 路徑))
        # 回傳這個值給呼叫端。
        return 已勾選

    # =========================
    # 預覽
    # =========================
    def 更新勾選摘要(self):
        # 設定變數或屬性 已勾選數量 的值。
        已勾選數量 = 0
        # 設定變數或屬性 已勾選總大小 的值。
        已勾選總大小 = 0.0

        # 開始迴圈，逐一處理：for 項目, 路徑 in self.項目路徑對照.items()。
        for 項目, 路徑 in self.項目路徑對照.items():
            # 設定變數或屬性 值 的值。
            值 = self.tree.item(項目, "values")
            # 判斷條件是否成立：if 值 and 值[0] == "☑"。
            if 值 and 值[0] == "☑":
                # 設定變數或屬性 已勾選數量 + 的值。
                已勾選數量 += 1
                # 判斷條件是否成立：if os.path.exists(路徑)。
                if os.path.exists(路徑):
                    # 設定變數或屬性 已勾選總大小 + 的值。
                    已勾選總大小 += self.取得檔案大小MB(路徑)

        # 更新介面元件或物件的設定值。
        self.勾選摘要標籤.config(
            # 設定變數或屬性 text 的值。
            text=f"已勾選 {已勾選數量} 個項目，總大小 {已勾選總大小:.2f} MB"
        # 執行這行程式：)
        )

    # 定義函式 清空列表，處理對應的操作流程。
    def 清空列表(self):
        # 開始迴圈，逐一處理：for 項目 in self.tree.get_children()。
        for 項目 in self.tree.get_children():
            # 從介面或資料結構中刪除指定項目。
            self.tree.delete(項目)

        # 執行這行程式：self.項目路徑對照.clear()
        self.項目路徑對照.clear()
        # 更新介面元件或物件的設定值。
        self.結果摘要標籤.config(text="尚未開始掃描")
        # 更新介面元件或物件的設定值。
        self.勾選摘要標籤.config(text="已勾選 0 個項目，總大小 0.00 MB")
        # 執行這行程式：self.清空預覽()
        self.清空預覽()

    # 定義函式 更新結果摘要，處理對應的操作流程。
    def 更新結果摘要(self):
        # 設定變數或屬性 群組數 的值。
        群組數 = 0
        # 設定變數或屬性 檔案數 的值。
        檔案數 = 0
        # 設定變數或屬性 總大小MB 的值。
        總大小MB = 0.0

        # 開始迴圈，逐一處理：for 項目 in self.tree.get_children()。
        for 項目 in self.tree.get_children():
            # 設定變數或屬性 子項目列表 的值。
            子項目列表 = self.tree.get_children(項目)
            # 判斷條件是否成立：if 子項目列表。
            if 子項目列表:
                # 設定變數或屬性 群組數 + 的值。
                群組數 += 1

            # 開始迴圈，逐一處理：for 子項目 in 子項目列表。
            for 子項目 in 子項目列表:
                # 設定變數或屬性 檔案數 + 的值。
                檔案數 += 1
                # 取得變數、控制元件或字典中的值。
                路徑 = self.項目路徑對照.get(子項目)
                # 判斷條件是否成立：if 路徑 and os.path.exists(路徑)。
                if 路徑 and os.path.exists(路徑):
                    # 設定變數或屬性 總大小MB + 的值。
                    總大小MB += self.取得檔案大小MB(路徑)

        # 判斷條件是否成立：if 群組數 == 0 and 檔案數 == 0。
        if 群組數 == 0 and 檔案數 == 0:
            # 更新介面元件或物件的設定值。
            self.結果摘要標籤.config(text="目前沒有結果項目")
            # 更新介面元件或物件的設定值。
            self.狀態標籤.config(text="列表已更新", foreground="black")
        # 處理前面條件都不符合時的情況。
        else:
            # 更新介面元件或物件的設定值。
            self.結果摘要標籤.config(
                # 設定變數或屬性 text 的值。
                text=f"目前剩餘 {群組數} 組，{檔案數} 個項目，總大小 {總大小MB:.2f} MB"
            # 執行這行程式：)
            )
            # 更新介面元件或物件的設定值。
            self.狀態標籤.config(
                # 設定變數或屬性 text 的值。
                text=f"目前剩餘 {群組數} 組，{檔案數} 個可處理檔案",
                # 設定變數或屬性 foreground 的值。
                foreground="black"
            # 執行這行程式：)
            )

        # 執行這行程式：self.更新勾選摘要()
        self.更新勾選摘要()



