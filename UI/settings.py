import tkinter as tk
from tkinter import ttk, messagebox
from core.config import 儲存設定, 讀取設定


class 設定分頁(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        設定 = 讀取設定()
        self.語言 = tk.StringVar(value=設定.get("語言", "繁體中文"))

        ttk.Label(self, text="選擇語言：").pack(pady=10)

        self.語言選單 = ttk.Combobox(
            self,
            textvariable=self.語言,
            values=["繁體中文", "English", "日本語"],
            state="readonly"
        )
        self.語言選單.pack(pady=5)

        ttk.Button(self, text="儲存", command=self.儲存).pack(pady=10)

    def 儲存(self):
        儲存設定({"語言": self.語言.get()})
        messagebox.showinfo("提示", "設定已儲存")