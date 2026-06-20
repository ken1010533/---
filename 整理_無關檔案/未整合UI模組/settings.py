# UI/settings.py
# 載入模組：tkinter as tk。
import tkinter as tk
# 從其他模組載入需要的功能：from tkinter import ttk, messagebox。
from tkinter import ttk, messagebox
# 從其他模組載入需要的功能：from core.config import 儲存設定, 讀取設定。
from core.config import 儲存設定, 讀取設定


# 定義類別，集中管理相關資料與方法：class 設定分頁(ttk.Frame)。
class 設定分頁(ttk.Frame):
    # 定義函式，封裝可重複呼叫的流程：def __init__(self, parent, main_app)。
    def __init__(self, parent, main_app):
        # 執行這行程式：super().__init__(parent)
        super().__init__(parent)
        # 設定變數或屬性的值：self.main_app。
        self.main_app = main_app

        # 設定變數或屬性的值：設定。
        設定 = 讀取設定()
        # 取得資料或設定值。
        self.語言 = tk.StringVar(value=設定.get("語言", "繁體中文"))
        # 取得資料或設定值。
        self.允許刪除 = tk.BooleanVar(value=設定.get("允許刪除重複檔案", False))

        # 把介面元件放到畫面上。
        ttk.Label(self, text="⚙️ 應用程式設定", font=("Arial", 14)).pack(pady=10)

        # 語言選擇
        # 把介面元件放到畫面上。
        ttk.Label(self, text="選擇語言：").pack(pady=5)
        # 執行這行程式：ttk.Combobox(
        ttk.Combobox(
            # 執行這行程式：self,
            self,
            # 設定變數或屬性的值：textvariable。
            textvariable=self.語言,
            # 設定變數或屬性的值：values。
            values=["繁體中文", "English", "日本語"],
            # 設定變數或屬性的值：state。
            state="readonly"
        # 把介面元件放到畫面上。
        ).pack(pady=5)

        # 刪除功能開關
        # 執行這行程式：ttk.Checkbutton(
        ttk.Checkbutton(
            # 執行這行程式：self,
            self,
            # 設定變數或屬性的值：text。
            text="允許刪除重複檔案（⚠️ 請小心使用）",
            # 設定變數或屬性的值：variable。
            variable=self.允許刪除
        # 把介面元件放到畫面上。
        ).pack(pady=10)

        # 把介面元件放到畫面上。
        ttk.Button(self, text="💾 儲存設定", command=self.儲存).pack(pady=10)

        # 設定變數或屬性的值：ttk.Button(self, text。
        ttk.Button(self, text="返回首頁",
                   # 把介面元件放到畫面上。
                   command=lambda: self.main_app.notebook.select(0)).pack(pady=10)

    # 定義函式，封裝可重複呼叫的流程：def 儲存(self)。
    def 儲存(self):
        # 執行這行程式：儲存設定({
        儲存設定({
            # 取得資料或設定值。
            "語言": self.語言.get(),
            # 取得資料或設定值。
            "允許刪除重複檔案": self.允許刪除.get()
        # 執行這行程式：})
        })
        # 執行這行程式：messagebox.showinfo("提示", "設定已儲存")
        messagebox.showinfo("提示", "設定已儲存")
