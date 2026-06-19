# UI/settings.py
import tkinter as tk
import os
from tkinter import ttk, messagebox, filedialog
from core.config import 儲存設定, 讀取設定


class 設定分頁(ttk.Frame):
    def __init__(self, parent, main_app):
        super().__init__(parent)
        self.main_app = main_app

        設定 = 讀取設定()
        self.允許刪除 = tk.BooleanVar(value=設定.get("允許刪除重複檔案", False))
        self.輸出檔名 = tk.StringVar(value=設定.get("Excel輸出檔名", "重複檔案.xlsx"))
        self.掃描模式 = tk.StringVar(value=設定.get("掃描模式", "完整"))
        self.啟用忽略路徑 = tk.BooleanVar(value=設定.get("啟用忽略掃描路徑", True))
        self.忽略路徑列表 = [
            os.path.normpath(os.path.abspath(路徑))
            for 路徑 in 設定.get("忽略掃描路徑", [])
            if 路徑
        ]

        self.columnconfigure(0, weight=1)
        self.rowconfigure(7, weight=1)

        ttk.Label(self, text="應用程式設定", font=("Microsoft JhengHei UI", 13, "bold")).grid(
            row=0, column=0, sticky="w", padx=10, pady=(10, 12)
        )

        ttk.Checkbutton(
            self,
            text="允許移到回收桶",
            variable=self.允許刪除
        ).grid(row=1, column=0, sticky="w", padx=10, pady=(0, 10))

        ttk.Label(self, text="Excel 輸出檔名").grid(row=2, column=0, sticky="w", padx=10)
        ttk.Entry(self, textvariable=self.輸出檔名).grid(row=3, column=0, sticky="ew", padx=10, pady=(2, 8))

        ttk.Label(self, text="掃描模式").grid(row=4, column=0, sticky="w", padx=10)
        ttk.Combobox(
            self,
            textvariable=self.掃描模式,
            values=["完整", "快速"],
            state="readonly"
        ).grid(row=5, column=0, sticky="ew", padx=10, pady=(2, 10))

        ttk.Checkbutton(
            self,
            text="啟用忽略掃描路徑",
            variable=self.啟用忽略路徑
        ).grid(row=6, column=0, sticky="w", padx=10, pady=(2, 6))

        忽略框架 = ttk.LabelFrame(self, text="忽略掃描路徑")
        忽略框架.grid(row=7, column=0, sticky="nsew", padx=10, pady=(0, 10))
        忽略框架.columnconfigure(0, weight=1)
        忽略框架.rowconfigure(0, weight=1)

        self.忽略清單 = tk.Listbox(忽略框架, height=7, exportselection=False)
        self.忽略清單.grid(row=0, column=0, sticky="nsew")
        忽略滾動條 = ttk.Scrollbar(忽略框架, orient="vertical", command=self.忽略清單.yview)
        忽略滾動條.grid(row=0, column=1, sticky="ns")
        self.忽略清單.configure(yscrollcommand=忽略滾動條.set)

        忽略按鈕列 = ttk.Frame(忽略框架)
        忽略按鈕列.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(6, 0))
        for 欄位 in range(3):
            忽略按鈕列.columnconfigure(欄位, weight=1, uniform="忽略按鈕")
        ttk.Button(忽略按鈕列, text="加入", command=self.加入忽略路徑).grid(row=0, column=0, sticky="ew", padx=(0, 4))
        ttk.Button(忽略按鈕列, text="移除", command=self.移除忽略路徑).grid(row=0, column=1, sticky="ew", padx=4)
        ttk.Button(忽略按鈕列, text="清空", command=self.清空忽略路徑).grid(row=0, column=2, sticky="ew", padx=(4, 0))

        ttk.Button(self, text="儲存設定", command=self.儲存).grid(row=8, column=0, sticky="ew", padx=10, pady=(0, 10))
        self.刷新忽略清單()

    def 刷新忽略清單(self):
        self.忽略清單.delete(0, "end")
        for 路徑 in self.忽略路徑列表:
            self.忽略清單.insert("end", 路徑)

    def 加入忽略路徑(self):
        while True:
            路徑 = filedialog.askdirectory(title="選擇要忽略的資料夾（取消結束）")
            if not 路徑:
                break

            正規路徑 = os.path.normpath(os.path.abspath(路徑))
            if 正規路徑 not in self.忽略路徑列表:
                self.忽略路徑列表.append(正規路徑)

            繼續 = messagebox.askyesno("繼續加入", "要再加入另一個忽略路徑嗎？")
            if not 繼續:
                break

        self.刷新忽略清單()

    def 移除忽略路徑(self):
        選取索引 = list(self.忽略清單.curselection())
        if not 選取索引:
            messagebox.showinfo("提示", "請先選擇要移除的忽略路徑")
            return

        for 索引 in reversed(選取索引):
            del self.忽略路徑列表[索引]
        self.刷新忽略清單()

    def 清空忽略路徑(self):
        if not self.忽略路徑列表:
            return
        if messagebox.askyesno("確認清空", "確定要清空所有忽略掃描路徑嗎？"):
            self.忽略路徑列表.clear()
            self.刷新忽略清單()

    def 儲存(self):
        輸出檔名 = self.輸出檔名.get().strip() or "重複檔案.xlsx"

        if not 輸出檔名.lower().endswith(".xlsx"):
            輸出檔名 += ".xlsx"

        儲存設定({
            "允許刪除重複檔案": self.允許刪除.get(),
            "Excel輸出檔名": 輸出檔名,
            "掃描模式": self.掃描模式.get(),
            "啟用忽略掃描路徑": self.啟用忽略路徑.get(),
            "忽略掃描路徑": self.忽略路徑列表
        })
        self.輸出檔名.set(輸出檔名)
        messagebox.showinfo("提示", "設定已儲存")
