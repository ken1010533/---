# 路徑管理 mixin，負責新增、瀏覽、刪除、保存與載入掃描資料夾。
import json
import os
import tkinter as tk
from tkinter import ttk, filedialog


class 路徑管理Mixin:
    def 新增路徑(self, 初始路徑=""):
        # 設定變數或屬性 路徑框架 的值。
        路徑框架 = ttk.Frame(self.路徑內部框架)
        # 將這個介面元件放入畫面，並設定版面配置。
        路徑框架.pack(fill="x", pady=3)

        # 設定變數或屬性 路徑變數 的值。
        路徑變數 = tk.StringVar(value=初始路徑)

        # 設定變數或屬性 輸入框 的值。
        輸入框 = ttk.Entry(路徑框架, textvariable=路徑變數)
        # 將這個介面元件放入畫面，並設定版面配置。
        輸入框.pack(side="left", fill="x", expand=True, padx=(0, 6))

        # 執行這行程式：ttk.Button(
        ttk.Button(
            # 執行這行程式：路徑框架,
            路徑框架,
            # 設定變數或屬性 text 的值。
            text="瀏覽",
            # 設定變數或屬性 width 的值。
            width=8,
            # 設定變數或屬性 command 的值。
            command=lambda: self.瀏覽資料夾(路徑變數)
        # 將這個介面元件放入畫面，並設定版面配置。
        ).pack(side="left", padx=(0, 6))

        # 執行這行程式：ttk.Button(
        ttk.Button(
            # 執行這行程式：路徑框架,
            路徑框架,
            # 設定變數或屬性 text 的值。
            text="刪除",
            # 設定變數或屬性 width 的值。
            width=8,
            # 設定變數或屬性 command 的值。
            command=lambda: self.刪除路徑(路徑框架, 路徑變數)
        # 將這個介面元件放入畫面，並設定版面配置。
        ).pack(side="left")

        # 把新資料加入清單尾端。
        self.路徑框架列表.append(路徑框架)
        # 把新資料加入清單尾端。
        self.資料夾路徑列表.append(路徑變數)
        # 執行這行程式：self.儲存路徑設定()
        self.儲存路徑設定()

    # 定義函式 瀏覽資料夾，處理對應的操作流程。
    def 瀏覽資料夾(self, 路徑變數):
        # 開啟檔案/資料夾選擇對話框。
        folder = filedialog.askdirectory()
        # 判斷條件是否成立：if folder。
        if folder:
            # 設定變數或控制元件目前的值。
            路徑變數.set(os.path.normpath(os.path.abspath(folder)))
            # 執行這行程式：self.儲存路徑設定()
            self.儲存路徑設定()

    # 定義函式 刪除路徑，處理對應的操作流程。
    def 刪除路徑(self, 路徑框架, 路徑變數):
        # 執行這行程式：路徑框架.destroy()
        路徑框架.destroy()

        # 判斷條件是否成立：if 路徑框架 in self.路徑框架列表。
        if 路徑框架 in self.路徑框架列表:
            # 從清單移除指定資料。
            self.路徑框架列表.remove(路徑框架)

        # 判斷條件是否成立：if 路徑變數 in self.資料夾路徑列表。
        if 路徑變數 in self.資料夾路徑列表:
            # 從清單移除指定資料。
            self.資料夾路徑列表.remove(路徑變數)

        # 執行這行程式：self.儲存路徑設定()
        self.儲存路徑設定()

        # 判斷條件是否成立：if not self.資料夾路徑列表。
        if not self.資料夾路徑列表:
            # 執行這行程式：self.新增路徑()
            self.新增路徑()

    # 定義函式 儲存路徑設定，處理對應的操作流程。
    def 儲存路徑設定(self):
        # 設定變數或屬性 路徑資料 的值。
        路徑資料 = []
        # 開始迴圈，逐一處理：for 路徑變數 in self.資料夾路徑列表。
        for 路徑變數 in self.資料夾路徑列表:
            # 取得變數、控制元件或字典中的值。
            路徑文字 = 路徑變數.get().strip()
            # 判斷條件是否成立：if 路徑文字。
            if 路徑文字:
                # 把新資料加入清單尾端。
                路徑資料.append(os.path.normpath(os.path.abspath(路徑文字)))

        # 使用 with 管理資源生命週期：with open("last_paths.json", "w", encoding="utf-8") as f。
        with open("last_paths.json", "w", encoding="utf-8") as f:
            # 讀取或寫入 JSON 格式資料。
            json.dump(路徑資料, f, ensure_ascii=False, indent=4)

    # 定義函式 載入上次路徑，處理對應的操作流程。
    def 載入上次路徑(self):
        # 判斷條件是否成立：if os.path.exists("last_paths.json")。
        if os.path.exists("last_paths.json"):
            # 開始嘗試執行可能會出錯的程式區塊。
            try:
                # 使用 with 管理資源生命週期：with open("last_paths.json", "r", encoding="utf-8") as f。
                with open("last_paths.json", "r", encoding="utf-8") as f:
                    # 讀取或寫入 JSON 格式資料。
                    路徑資料 = json.load(f)

                # 開始迴圈，逐一處理：for 路徑 in 路徑資料。
                for 路徑 in 路徑資料:
                    # 處理或檢查檔案系統路徑。
                    self.新增路徑(os.path.normpath(os.path.abspath(路徑)))
            # 捕捉例外錯誤，避免程式直接中斷。
            except Exception:
                # 此處不執行額外動作，保留流程位置。
                pass

        # 判斷條件是否成立：if not self.資料夾路徑列表。
        if not self.資料夾路徑列表:
            # 執行這行程式：self.新增路徑()
            self.新增路徑()

    # =========================
    # 掃描控制
    # =========================

