# UI/settings.py
import tkinter as tk
from tkinter import ttk, messagebox
from core.config import 儲存設定, 讀取設定


class 設定分頁(ttk.Frame):
    def __init__(self, parent, main_app):
        super().__init__(parent)
        self.main_app = main_app

        設定 = 讀取設定()
        self.語言 = tk.StringVar(value=設定.get("語言", "繁體中文"))
        self.允許刪除 = tk.BooleanVar(value=設定.get("允許刪除重複檔案", False))

        ttk.Label(self, text="⚙️ 應用程式設定", font=("Arial", 14)).pack(pady=10)

        # 語言選擇
        ttk.Label(self, text="選擇語言：").pack(pady=5)
        ttk.Combobox(
            self,
            textvariable=self.語言,
            values=["繁體中文", "English", "日本語"],
            state="readonly"
        ).pack(pady=5)

        # 刪除功能開關
        ttk.Checkbutton(
            self,
            text="允許刪除重複檔案（⚠️ 請小心使用）",
            variable=self.允許刪除
        ).pack(pady=10)

        ttk.Button(self, text="💾 儲存設定", command=self.儲存).pack(pady=10)

        ttk.Button(self, text="返回首頁",
                   command=lambda: self.main_app.notebook.select(0)).pack(pady=10)

    def 儲存(self):
        儲存設定({
            "語言": self.語言.get(),
            "允許刪除重複檔案": self.允許刪除.get()
        })
        messagebox.showinfo("提示", "設定已儲存")