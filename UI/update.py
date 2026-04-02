from tkinter import ttk, messagebox
from core.自動更新 import 檢查更新


class 更新分頁(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        ttk.Label(self, text="版本：1.0.0").pack(pady=10)

        ttk.Button(self, text="檢查更新", command=self.檢查).pack(pady=10)

    def 檢查(self):
        最新版本 = 檢查更新()

        if 最新版本:
            messagebox.showinfo("更新", f"發現新版本：{最新版本}")
        else:
            messagebox.showinfo("更新", "已是最新版本")