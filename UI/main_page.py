# 主頁面模組，組合路徑管理、結果表格與預覽功能，並保留掃描/刪除/匯出主流程。
import os
import threading
import tkinter as tk
from tkinter import ttk, messagebox

from send2trash import send2trash

from core.duplicate_finder import 找出重複檔案
from core.excel_export import 輸出Excel
from UI.path_panel import 路徑管理Mixin
from UI.preview_panel import 預覽Mixin
from UI.result_table import 結果表格Mixin


class 主頁面區域(路徑管理Mixin, 結果表格Mixin, 預覽Mixin, ttk.Frame):
    def __init__(self, parent):
        # 執行這行程式：super().__init__(parent)
        super().__init__(parent)

        # 設定變數或屬性 self.parent 的值。
        self.parent = parent
        # 設定變數或屬性 self.資料夾路徑列表 的值。
        self.資料夾路徑列表 = []
        # 設定變數或屬性 self.路徑框架列表 的值。
        self.路徑框架列表 = []
        # 設定變數或屬性 self.最後掃描結果 的值。
        self.最後掃描結果 = []
        # 設定變數或屬性 self.項目路徑對照 的值。
        self.項目路徑對照 = {}

        # 設定變數或屬性 self.掃描中 的值。
        self.掃描中 = False
        # 設定變數或屬性 self.取消掃描中 的值。
        self.取消掃描中 = False
        # 設定變數或屬性 self.刪除進行中 的值。
        self.刪除進行中 = False

        # 設定變數或屬性 self.預覽圖片物件 的值。
        self.預覽圖片物件 = None

        # 執行這行程式：self.建立介面()
        self.建立介面()
        # 執行這行程式：self.載入上次路徑()
        self.載入上次路徑()

    # =========================
    # 建立介面
    # =========================
    # 定義函式 建立介面，處理對應的操作流程。
    def 建立介面(self):
        # 設定變數或屬性 上方區域 的值。
        上方區域 = ttk.Frame(self)
        # 將這個介面元件放入畫面，並設定版面配置。
        上方區域.pack(fill="x")

        # 設定變數或屬性 路徑管理框架 的值。
        路徑管理框架 = ttk.LabelFrame(上方區域, text="📁 檔案路徑管理", style="區塊.TLabelframe")
        # 將這個介面元件放入畫面，並設定版面配置。
        路徑管理框架.pack(fill="x", pady=(0, 8))

        # 設定變數或屬性 路徑說明 的值。
        路徑說明 = ttk.Label(
            # 執行這行程式：路徑管理框架,
            路徑管理框架,
            # 設定變數或屬性 text 的值。
            text="可同時加入多個資料夾，掃描時會依序檢查所有圖片與影片檔案。"
        # 執行這行程式：)
        )
        # 將這個介面元件放入畫面，並設定版面配置。
        路徑說明.pack(anchor="w", pady=(0, 8))

        # 設定變數或屬性 路徑清單外框 的值。
        路徑清單外框 = ttk.Frame(路徑管理框架)
        # 將這個介面元件放入畫面，並設定版面配置。
        路徑清單外框.pack(fill="x")

        # 設定變數或屬性 self.路徑畫布 的值。
        self.路徑畫布 = tk.Canvas(路徑清單外框, height=150, highlightthickness=0)
        # 設定變數或屬性 self.路徑滾動條 的值。
        self.路徑滾動條 = ttk.Scrollbar(路徑清單外框, orient="vertical", command=self.路徑畫布.yview)
        # 更新介面元件或物件的設定值。
        self.路徑畫布.configure(yscrollcommand=self.路徑滾動條.set)

        # 將這個介面元件放入畫面，並設定版面配置。
        self.路徑畫布.pack(side="left", fill="both", expand=True)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.路徑滾動條.pack(side="right", fill="y")

        # 設定變數或屬性 self.路徑內部框架 的值。
        self.路徑內部框架 = ttk.Frame(self.路徑畫布)
        # 設定變數或屬性 self.路徑畫布.create_window((0, 0), window 的值。
        self.路徑畫布.create_window((0, 0), window=self.路徑內部框架, anchor="nw")

        # 綁定事件，讓使用者操作時觸發指定函式。
        self.路徑內部框架.bind(
            # 執行這行程式："<Configure>",
            "<Configure>",
            # 更新介面元件或物件的設定值。
            lambda e: self.路徑畫布.configure(scrollregion=self.路徑畫布.bbox("all"))
        # 執行這行程式：)
        )

        # 設定變數或屬性 路徑按鈕列 的值。
        路徑按鈕列 = ttk.Frame(路徑管理框架)
        # 將這個介面元件放入畫面，並設定版面配置。
        路徑按鈕列.pack(fill="x", pady=(8, 0))
        # 將這個介面元件放入畫面，並設定版面配置。
        ttk.Button(路徑按鈕列, text="➕ 新增路徑", command=self.新增路徑).pack(side="right")

        # 設定變數或屬性 操作框架 的值。
        操作框架 = ttk.LabelFrame(上方區域, text="🛠 操作功能", style="區塊.TLabelframe")
        # 將這個介面元件放入畫面，並設定版面配置。
        操作框架.pack(fill="x", pady=(0, 8))

        # 設定變數或屬性 按鈕框架 的值。
        按鈕框架 = ttk.Frame(操作框架)
        # 將這個介面元件放入畫面，並設定版面配置。
        按鈕框架.pack(fill="x")

        # 設定變數或屬性 self.開始掃描按鈕 的值。
        self.開始掃描按鈕 = ttk.Button(按鈕框架, text="🔍 開始掃描", command=self.開始掃描, width=14)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.開始掃描按鈕.pack(side="left", padx=(0, 6))

        # 設定變數或屬性 self.取消按鈕 的值。
        self.取消按鈕 = ttk.Button(按鈕框架, text="⛔ 取消", command=self.取消目前作業, width=10, state="disabled")
        # 將這個介面元件放入畫面，並設定版面配置。
        self.取消按鈕.pack(side="left", padx=(0, 6))

        # 設定變數或屬性 self.開啟結果按鈕 的值。
        self.開啟結果按鈕 = ttk.Button(按鈕框架, text="📂 開啟上次結果", command=self.開啟上次結果, width=16)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.開啟結果按鈕.pack(side="left", padx=(0, 6))

        # 設定變數或屬性 self.預覽按鈕 的值。
        self.預覽按鈕 = ttk.Button(按鈕框架, text="👁 外部開啟", command=self.即時預覽, width=12)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.預覽按鈕.pack(side="left", padx=(0, 6))

        # 設定變數或屬性 self.匯出按鈕 的值。
        self.匯出按鈕 = ttk.Button(按鈕框架, text="📎 匯出 Excel", command=self.匯出Excel, width=14)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.匯出按鈕.pack(side="left", padx=(0, 6))

        # 設定變數或屬性 self.刪除按鈕 的值。
        self.刪除按鈕 = ttk.Button(按鈕框架, text="🗑 移到回收桶", command=self.刪除已勾選檔案, width=14)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.刪除按鈕.pack(side="left", padx=(0, 6))

        # 設定變數或屬性 self.全部勾選按鈕 的值。
        self.全部勾選按鈕 = ttk.Button(按鈕框架, text="☑ 全部勾選", command=self.全部勾選, width=12)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.全部勾選按鈕.pack(side="left", padx=(12, 6))

        # 設定變數或屬性 self.全部取消按鈕 的值。
        self.全部取消按鈕 = ttk.Button(按鈕框架, text="☐ 全部取消", command=self.全部取消勾選, width=12)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.全部取消按鈕.pack(side="left")

        # 設定變數或屬性 進度框架 的值。
        進度框架 = ttk.Frame(操作框架)
        # 將這個介面元件放入畫面，並設定版面配置。
        進度框架.pack(fill="x", pady=(10, 0))

        # 設定變數或屬性 self.進度條 的值。
        self.進度條 = ttk.Progressbar(進度框架, mode="determinate", maximum=100)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.進度條.pack(fill="x", pady=(0, 6))

        # 設定變數或屬性 self.進度文字標籤 的值。
        self.進度文字標籤 = ttk.Label(進度框架, text="尚未開始掃描")
        # 將這個介面元件放入畫面，並設定版面配置。
        self.進度文字標籤.pack(anchor="w")

        # 設定變數或屬性 中下區域 的值。
        中下區域 = ttk.Panedwindow(self, orient="horizontal")
        # 將這個介面元件放入畫面，並設定版面配置。
        中下區域.pack(fill="both", expand=True)

        # 設定變數或屬性 左側結果框 的值。
        左側結果框 = ttk.Frame(中下區域)
        # 設定變數或屬性 右側預覽框 的值。
        右側預覽框 = ttk.Frame(中下區域, width=320)

        # 設定變數或屬性 中下區域.add(左側結果框, weight 的值。
        中下區域.add(左側結果框, weight=4)
        # 設定變數或屬性 中下區域.add(右側預覽框, weight 的值。
        中下區域.add(右側預覽框, weight=1)

        # 設定變數或屬性 結果框架 的值。
        結果框架 = ttk.LabelFrame(左側結果框, text="📋 重複檔案結果", style="區塊.TLabelframe")
        # 將這個介面元件放入畫面，並設定版面配置。
        結果框架.pack(fill="both", expand=True)

        # 設定變數或屬性 結果上方資訊列 的值。
        結果上方資訊列 = ttk.Frame(結果框架)
        # 將這個介面元件放入畫面，並設定版面配置。
        結果上方資訊列.pack(fill="x", pady=(0, 8))

        # 設定變數或屬性 self.結果摘要標籤 的值。
        self.結果摘要標籤 = ttk.Label(結果上方資訊列, text="尚未開始掃描")
        # 將這個介面元件放入畫面，並設定版面配置。
        self.結果摘要標籤.pack(side="left")

        # 設定變數或屬性 self.勾選摘要標籤 的值。
        self.勾選摘要標籤 = ttk.Label(結果上方資訊列, text="已勾選 0 個項目，總大小 0.00 MB")
        # 將這個介面元件放入畫面，並設定版面配置。
        self.勾選摘要標籤.pack(side="right")

        # 設定變數或屬性 self.結果樹狀框架 的值。
        self.結果樹狀框架 = ttk.Frame(結果框架)
        # 將這個介面元件放入畫面，並設定版面配置。
        self.結果樹狀框架.pack(fill="both", expand=True)

        # 設定變數或屬性 columns 的值。
        columns = ("選取", "類型", "檔案名稱", "完整路徑", "大小(MB)")
        # 設定變數或屬性 self.tree 的值。
        self.tree = ttk.Treeview(
            # 執行這行程式：self.結果樹狀框架,
            self.結果樹狀框架,
            # 設定變數或屬性 columns 的值。
            columns=columns,
            # 設定變數或屬性 show 的值。
            show="tree headings",
            # 設定變數或屬性 selectmode 的值。
            selectmode="browse"
        # 執行這行程式：)
        )

        # 設定變數或屬性 self.tree.heading("#0", text 的值。
        self.tree.heading("#0", text="群組")
        # 設定變數或屬性 self.tree.heading("選取", text 的值。
        self.tree.heading("選取", text="刪除")
        # 設定變數或屬性 self.tree.heading("類型", text 的值。
        self.tree.heading("類型", text="類型")
        # 設定變數或屬性 self.tree.heading("檔案名稱", text 的值。
        self.tree.heading("檔案名稱", text="檔案名稱")
        # 設定變數或屬性 self.tree.heading("完整路徑", text 的值。
        self.tree.heading("完整路徑", text="完整路徑")
        # 設定變數或屬性 self.tree.heading("大小(MB)", text 的值。
        self.tree.heading("大小(MB)", text="大小(MB)")

        # 設定變數或屬性 self.tree.column("#0", width 的值。
        self.tree.column("#0", width=100, anchor="w", stretch=False)
        # 設定變數或屬性 self.tree.column("選取", width 的值。
        self.tree.column("選取", width=70, anchor="center", stretch=False)
        # 設定變數或屬性 self.tree.column("類型", width 的值。
        self.tree.column("類型", width=70, anchor="center", stretch=False)
        # 設定變數或屬性 self.tree.column("檔案名稱", width 的值。
        self.tree.column("檔案名稱", width=220, anchor="w")
        # 設定變數或屬性 self.tree.column("完整路徑", width 的值。
        self.tree.column("完整路徑", width=500, anchor="w")
        # 設定變數或屬性 self.tree.column("大小(MB)", width 的值。
        self.tree.column("大小(MB)", width=100, anchor="center", stretch=False)

        # 設定變數或屬性 self.tree_y_scroll 的值。
        self.tree_y_scroll = ttk.Scrollbar(self.結果樹狀框架, orient="vertical", command=self.tree.yview)
        # 設定變數或屬性 self.tree_x_scroll 的值。
        self.tree_x_scroll = ttk.Scrollbar(self.結果樹狀框架, orient="horizontal", command=self.tree.xview)

        # 更新介面元件或物件的設定值。
        self.tree.configure(
            # 設定變數或屬性 yscrollcommand 的值。
            yscrollcommand=self.tree_y_scroll.set,
            # 設定變數或屬性 xscrollcommand 的值。
            xscrollcommand=self.tree_x_scroll.set
        # 執行這行程式：)
        )

        # 用 grid 方式將介面元件放到指定列欄。
        self.tree.grid(row=0, column=0, sticky="nsew")
        # 用 grid 方式將介面元件放到指定列欄。
        self.tree_y_scroll.grid(row=0, column=1, sticky="ns")
        # 用 grid 方式將介面元件放到指定列欄。
        self.tree_x_scroll.grid(row=1, column=0, sticky="ew")

        # 設定變數或屬性 self.結果樹狀框架.rowconfigure(0, weight 的值。
        self.結果樹狀框架.rowconfigure(0, weight=1)
        # 設定變數或屬性 self.結果樹狀框架.columnconfigure(0, weight 的值。
        self.結果樹狀框架.columnconfigure(0, weight=1)

        # 綁定事件，讓使用者操作時觸發指定函式。
        self.tree.bind("<Button-1>", self.點擊樹狀表格)
        # 綁定事件，讓使用者操作時觸發指定函式。
        self.tree.bind("<<TreeviewSelect>>", self.更新右側預覽)

        # 設定變數或屬性 預覽框架 的值。
        預覽框架 = ttk.LabelFrame(右側預覽框, text="🖼 預覽", style="區塊.TLabelframe")
        # 將這個介面元件放入畫面，並設定版面配置。
        預覽框架.pack(fill="both", expand=True)

        # 設定變數或屬性 self.預覽圖片標籤 的值。
        self.預覽圖片標籤 = ttk.Label(預覽框架, text="請在左側選擇檔案", anchor="center")
        # 將這個介面元件放入畫面，並設定版面配置。
        self.預覽圖片標籤.pack(fill="both", expand=True, pady=(10, 10))

        # 設定變數或屬性 self.預覽資訊標籤 的值。
        self.預覽資訊標籤 = ttk.Label(
            # 執行這行程式：預覽框架,
            預覽框架,
            # 設定變數或屬性 text 的值。
            text="類型：\n檔名：\n路徑：\n大小：",
            # 設定變數或屬性 justify 的值。
            justify="left"
        # 執行這行程式：)
        )
        # 將這個介面元件放入畫面，並設定版面配置。
        self.預覽資訊標籤.pack(fill="x", anchor="w")

        # 設定變數或屬性 狀態框架 的值。
        狀態框架 = ttk.Frame(self)
        # 將這個介面元件放入畫面，並設定版面配置。
        狀態框架.pack(fill="x", pady=(8, 0))

        # 設定變數或屬性 self.狀態標籤 的值。
        self.狀態標籤 = ttk.Label(狀態框架, text="就緒", style="狀態列.TLabel", foreground="gray")
        # 將這個介面元件放入畫面，並設定版面配置。
        self.狀態標籤.pack(side="left")

    # =========================
    # 路徑管理
    # =========================
    def 開始掃描(self):
        # 判斷條件是否成立：if self.掃描中 or self.刪除進行中。
        if self.掃描中 or self.刪除進行中:
            # 結束目前函式並回到呼叫端。
            return

        # 設定變數或屬性 有效路徑 的值。
        有效路徑 = []
        # 開始迴圈，逐一處理：for 路徑變數 in self.資料夾路徑列表。
        for 路徑變數 in self.資料夾路徑列表:
            # 取得變數、控制元件或字典中的值。
            路徑 = 路徑變數.get().strip()
            # 判斷條件是否成立：if 路徑。
            if 路徑:
                # 處理或檢查檔案系統路徑。
                正規路徑 = os.path.normpath(os.path.abspath(路徑))
                # 判斷條件是否成立：if os.path.exists(正規路徑)。
                if os.path.exists(正規路徑):
                    # 把新資料加入清單尾端。
                    有效路徑.append(正規路徑)

        # 判斷條件是否成立：if not 有效路徑。
        if not 有效路徑:
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showwarning("警告", "請至少新增一個有效的資料夾路徑")
            # 結束目前函式並回到呼叫端。
            return

        # 設定變數或屬性 self.掃描中 的值。
        self.掃描中 = True
        # 設定變數或屬性 self.取消掃描中 的值。
        self.取消掃描中 = False
        # 執行這行程式：self.設定按鈕狀態(False)
        self.設定按鈕狀態(False)
        # 更新介面元件或物件的設定值。
        self.取消按鈕.config(state="normal")
        # 執行這行程式：self.清空列表()
        self.清空列表()
        # 設定變數或屬性 self.最後掃描結果 的值。
        self.最後掃描結果 = []
        # 設定變數或屬性 self.進度條["value"] 的值。
        self.進度條["value"] = 0
        # 更新介面元件或物件的設定值。
        self.進度文字標籤.config(text="準備開始掃描...")
        # 更新介面元件或物件的設定值。
        self.狀態標籤.config(text="掃描中，請稍候...", foreground="blue")
        # 更新介面元件或物件的設定值。
        self.結果摘要標籤.config(text="正在掃描資料夾...")
        # 更新介面元件或物件的設定值。
        self.勾選摘要標籤.config(text="已勾選 0 個項目，總大小 0.00 MB")

        # 建立背景執行緒，避免耗時工作卡住介面。
        threading.Thread(target=self.掃描執行, args=(有效路徑,), daemon=True).start()

    # 定義函式 取消目前作業，處理對應的操作流程。
    def 取消目前作業(self):
        # 判斷條件是否成立：if self.掃描中。
        if self.掃描中:
            # 設定變數或屬性 self.取消掃描中 的值。
            self.取消掃描中 = True
            # 更新介面元件或物件的設定值。
            self.狀態標籤.config(text="正在取消掃描...", foreground="orange")
            # 更新介面元件或物件的設定值。
            self.進度文字標籤.config(text="正在取消掃描，請稍候...")
        # 如果前面的條件不成立，改判斷：elif self.刪除進行中。
        elif self.刪除進行中:
            # 更新介面元件或物件的設定值。
            self.狀態標籤.config(text="刪除進行中，暫不支援中途中止", foreground="orange")

    # 定義函式 掃描執行，處理對應的操作流程。
    def 掃描執行(self, 路徑列表):
        # 開始嘗試執行可能會出錯的程式區塊。
        try:
            # 定義函式 掃描進度回呼，處理對應的操作流程。
            def 掃描進度回呼(目前, 總數, 目前檔案):
                # 判斷條件是否成立：if self.取消掃描中。
                if self.取消掃描中:
                    # 結束目前函式並回到呼叫端。
                    return

                # 設定變數或屬性 百分比 的值。
                百分比 = (目前 / 總數) * 100
                # 執行這行程式：self.after(0, self.更新掃描進度, 目前, 總數, 百分比, 目前檔案)
                self.after(0, self.更新掃描進度, 目前, 總數, 百分比, 目前檔案)

            # 設定變數或屬性 所有重複 的值。
            所有重複 = 找出重複檔案(
                # 執行這行程式：路徑列表,
                路徑列表,
                # 設定變數或屬性 進度回呼 的值。
                進度回呼=掃描進度回呼,
                # 設定變數或屬性 是否取消 的值。
                是否取消=lambda: self.取消掃描中
            # 執行這行程式：)
            )

            # 判斷條件是否成立：if 所有重複 is None。
            if 所有重複 is None:
                # 執行這行程式：self.after(0, self.掃描已取消)
                self.after(0, self.掃描已取消)
                # 結束目前函式並回到呼叫端。
                return

            # 設定變數或屬性 self.最後掃描結果 的值。
            self.最後掃描結果 = 所有重複
            # 執行這行程式：self.after(0, self.顯示結果, 所有重複)
            self.after(0, self.顯示結果, 所有重複)

        # 捕捉例外錯誤，避免程式直接中斷。
        except Exception as e:
            # 執行這行程式：self.after(0, self.顯示錯誤, str(e))
            self.after(0, self.顯示錯誤, str(e))
    # 定義函式 更新掃描進度，處理對應的操作流程。
    def 更新掃描進度(self, 目前, 總數, 百分比, 目前檔案):
        # 設定變數或屬性 self.進度條["value"] 的值。
        self.進度條["value"] = 百分比
        # 處理或檢查檔案系統路徑。
        檔名 = os.path.basename(目前檔案) if 目前檔案 else ""
        # 更新介面元件或物件的設定值。
        self.進度文字標籤.config(
            # 設定變數或屬性 text 的值。
            text=f"掃描進度：{目前}/{總數}（{百分比:.1f}%）  目前檔案：{檔名}"
        # 執行這行程式：)
        )
        # 更新介面元件或物件的設定值。
        self.狀態標籤.config(
            # 設定變數或屬性 text 的值。
            text=f"掃描中：{目前}/{總數}（{百分比:.1f}%）",
            # 設定變數或屬性 foreground 的值。
            foreground="blue"
        # 執行這行程式：)
        )

    # 定義函式 掃描已取消，處理對應的操作流程。
    def 掃描已取消(self):
        # 設定變數或屬性 self.掃描中 的值。
        self.掃描中 = False
        # 設定變數或屬性 self.取消掃描中 的值。
        self.取消掃描中 = False
        # 執行這行程式：self.設定按鈕狀態(True)
        self.設定按鈕狀態(True)
        # 更新介面元件或物件的設定值。
        self.取消按鈕.config(state="disabled")
        # 設定變數或屬性 self.進度條["value"] 的值。
        self.進度條["value"] = 0
        # 更新介面元件或物件的設定值。
        self.狀態標籤.config(text="掃描已取消", foreground="orange")
        # 更新介面元件或物件的設定值。
        self.進度文字標籤.config(text="掃描已取消")
        # 執行這行程式：self.更新結果摘要()
        self.更新結果摘要()
        # 執行這行程式：self.更新勾選摘要()
        self.更新勾選摘要()
    def 掃描結束(self):
        # 設定變數或屬性 self.掃描中 的值。
        self.掃描中 = False
        # 設定變數或屬性 self.取消掃描中 的值。
        self.取消掃描中 = False
        # 執行這行程式：self.設定按鈕狀態(True)
        self.設定按鈕狀態(True)
        # 更新介面元件或物件的設定值。
        self.取消按鈕.config(state="disabled")

    # 定義函式 顯示錯誤，處理對應的操作流程。
    def 顯示錯誤(self, 錯誤訊息):
        # 執行這行程式：self.掃描結束()
        self.掃描結束()
        # 更新介面元件或物件的設定值。
        self.狀態標籤.config(text="掃描失敗", foreground="red")
        # 更新介面元件或物件的設定值。
        self.結果摘要標籤.config(text="掃描失敗，請檢查錯誤訊息")
        # 更新介面元件或物件的設定值。
        self.進度文字標籤.config(text="掃描失敗")
        # 顯示訊息對話框給使用者確認或閱讀。
        messagebox.showerror("錯誤", 錯誤訊息)

    # 定義函式 設定按鈕狀態，處理對應的操作流程。
    def 設定按鈕狀態(self, 啟用):
        # 設定變數或屬性 狀態 的值。
        狀態 = "normal" if 啟用 else "disabled"
        # 更新介面元件或物件的設定值。
        self.開始掃描按鈕.config(state=狀態)
        # 更新介面元件或物件的設定值。
        self.開啟結果按鈕.config(state=狀態)
        # 更新介面元件或物件的設定值。
        self.預覽按鈕.config(state=狀態)
        # 更新介面元件或物件的設定值。
        self.匯出按鈕.config(state=狀態)
        # 更新介面元件或物件的設定值。
        self.刪除按鈕.config(state=狀態)
        # 更新介面元件或物件的設定值。
        self.全部勾選按鈕.config(state=狀態)
        # 更新介面元件或物件的設定值。
        self.全部取消按鈕.config(state=狀態)

    # =========================
    # 儲存 / 開啟結果
    # =========================
    def 刪除已勾選檔案(self):
        # 判斷條件是否成立：if self.掃描中 or self.刪除進行中。
        if self.掃描中 or self.刪除進行中:
            # 結束目前函式並回到呼叫端。
            return

        # 設定變數或屬性 已勾選 的值。
        已勾選 = self.取得已勾選項目()

        # 判斷條件是否成立：if not 已勾選。
        if not 已勾選:
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showinfo("提示", "請先勾選要移到回收桶的檔案")
            # 結束目前函式並回到呼叫端。
            return

        # 顯示訊息對話框給使用者確認或閱讀。
        確認 = messagebox.askyesno(
            # 執行這行程式："確認移到回收桶",
            "確認移到回收桶",
            # 執行這行程式：f"共勾選 {len(已勾選)} 個檔案。\n\n確定要移到回收桶嗎？"
            f"共勾選 {len(已勾選)} 個檔案。\n\n確定要移到回收桶嗎？"
        # 執行這行程式：)
        )
        # 判斷條件是否成立：if not 確認。
        if not 確認:
            # 結束目前函式並回到呼叫端。
            return

        # 設定變數或屬性 self.刪除進行中 的值。
        self.刪除進行中 = True
        # 執行這行程式：self.設定按鈕狀態(False)
        self.設定按鈕狀態(False)
        # 更新介面元件或物件的設定值。
        self.取消按鈕.config(state="disabled")
        # 設定變數或屬性 self.進度條["value"] 的值。
        self.進度條["value"] = 0
        # 更新介面元件或物件的設定值。
        self.進度文字標籤.config(text="準備開始刪除...")
        # 更新介面元件或物件的設定值。
        self.狀態標籤.config(text="刪除中，請稍候...", foreground="blue")

        # 建立背景執行緒，避免耗時工作卡住介面。
        threading.Thread(target=self.刪除執行, args=(已勾選,), daemon=True).start()

    # 定義函式 刪除執行，處理對應的操作流程。
    def 刪除執行(self, 已勾選):
        # 設定變數或屬性 成功數 的值。
        成功數 = 0
        # 設定變數或屬性 失敗清單 的值。
        失敗清單 = []
        # 設定變數或屬性 總數 的值。
        總數 = len(已勾選)

        # 開始迴圈，逐一處理：for 索引, (項目ID, 路徑) in enumerate(已勾選, start=1)。
        for 索引, (項目ID, 路徑) in enumerate(已勾選, start=1):
            # 開始嘗試執行可能會出錯的程式區塊。
            try:
                # 處理或檢查檔案系統路徑。
                正規路徑 = os.path.normpath(os.path.abspath(路徑))

                # 判斷條件是否成立：if not os.path.exists(正規路徑)。
                if not os.path.exists(正規路徑):
                    # 執行這行程式：raise FileNotFoundError(f"找不到檔案：{正規路徑}")
                    raise FileNotFoundError(f"找不到檔案：{正規路徑}")

                # 將指定檔案移到系統回收桶。
                send2trash(正規路徑)
                # 設定變數或屬性 成功數 + 的值。
                成功數 += 1

                # 執行這行程式：self.after(0, self.刪除單筆完成更新UI, 項目ID)
                self.after(0, self.刪除單筆完成更新UI, 項目ID)

            # 捕捉例外錯誤，避免程式直接中斷。
            except Exception as e:
                # 把新資料加入清單尾端。
                失敗清單.append(f"{路徑}\n原因：{e}")

            # 設定變數或屬性 百分比 的值。
            百分比 = (索引 / 總數) * 100
            # 執行這行程式：self.after(0, self.更新刪除進度, 索引, 總數, 百分比)
            self.after(0, self.更新刪除進度, 索引, 總數, 百分比)

        # 執行這行程式：self.after(0, self.刪除完成, 成功數, 失敗清單)
        self.after(0, self.刪除完成, 成功數, 失敗清單)

    # 定義函式 更新刪除進度，處理對應的操作流程。
    def 更新刪除進度(self, 目前, 總數, 百分比):
        # 設定變數或屬性 self.進度條["value"] 的值。
        self.進度條["value"] = 百分比
        # 更新介面元件或物件的設定值。
        self.進度文字標籤.config(text=f"刪除進度：{目前}/{總數}（{百分比:.1f}%）")
        # 更新介面元件或物件的設定值。
        self.狀態標籤.config(text=f"刪除中：{目前}/{總數}（{百分比:.1f}%）", foreground="blue")

    # 定義函式 刪除單筆完成更新UI，處理對應的操作流程。
    def 刪除單筆完成更新UI(self, 項目ID):
        # 判斷條件是否成立：if self.tree.exists(項目ID)。
        if self.tree.exists(項目ID):
            # 設定變數或屬性 父項目 的值。
            父項目 = self.tree.parent(項目ID)
            # 從介面或資料結構中刪除指定項目。
            self.tree.delete(項目ID)

            # 判斷條件是否成立：if 項目ID in self.項目路徑對照。
            if 項目ID in self.項目路徑對照:
                # 執行這行程式：del self.項目路徑對照[項目ID]
                del self.項目路徑對照[項目ID]

            # 判斷條件是否成立：if 父項目 and self.tree.exists(父項目)。
            if 父項目 and self.tree.exists(父項目):
                # 判斷條件是否成立：if len(self.tree.get_children(父項目)) == 0。
                if len(self.tree.get_children(父項目)) == 0:
                    # 從介面或資料結構中刪除指定項目。
                    self.tree.delete(父項目)

        # 執行這行程式：self.更新結果摘要()
        self.更新結果摘要()
        # 執行這行程式：self.更新勾選摘要()
        self.更新勾選摘要()

    # 定義函式 刪除完成，處理對應的操作流程。
    def 刪除完成(self, 成功數, 失敗清單):
        # 設定變數或屬性 self.刪除進行中 的值。
        self.刪除進行中 = False
        # 執行這行程式：self.設定按鈕狀態(True)
        self.設定按鈕狀態(True)
        # 更新介面元件或物件的設定值。
        self.取消按鈕.config(state="disabled")
        # 執行這行程式：self.清空預覽()
        self.清空預覽()

        # 判斷條件是否成立：if 失敗清單。
        if 失敗清單:
            # 更新介面元件或物件的設定值。
            self.狀態標籤.config(text=f"刪除完成，成功 {成功數} 個，部分失敗", foreground="orange")
            # 更新介面元件或物件的設定值。
            self.進度文字標籤.config(text=f"刪除完成：成功 {成功數} 個，部分失敗")
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showwarning(
                # 執行這行程式："部分處理失敗",
                "部分處理失敗",
                # 執行這行程式：f"成功移到回收桶 {成功數} 個檔案。\n\n以下檔案處理失敗：\n\n" + "\n\n".join(失敗清單[:5])
                f"成功移到回收桶 {成功數} 個檔案。\n\n以下檔案處理失敗：\n\n" + "\n\n".join(失敗清單[:5])
            # 執行這行程式：)
            )
        # 處理前面條件都不符合時的情況。
        else:
            # 更新介面元件或物件的設定值。
            self.狀態標籤.config(text=f"刪除完成，成功 {成功數} 個", foreground="green")
            # 更新介面元件或物件的設定值。
            self.進度文字標籤.config(text=f"刪除完成：成功 {成功數} 個")
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showinfo("完成", f"已成功移到回收桶 {成功數} 個檔案")

    # =========================
    # 匯出
    # =========================
    # 定義函式 匯出Excel，處理對應的操作流程。
    def 匯出Excel(self):
        # 判斷條件是否成立：if not self.最後掃描結果。
        if not self.最後掃描結果:
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showinfo("提示", "沒有掃描結果可匯出，請先執行「開始掃描」")
            # 結束目前函式並回到呼叫端。
            return

        # 開始嘗試執行可能會出錯的程式區塊。
        try:
            # 執行這行程式：輸出Excel(self.最後掃描結果)
            輸出Excel(self.最後掃描結果)
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showinfo("成功", "Excel 已輸出並自動開啟")
        # 捕捉例外錯誤，避免程式直接中斷。
        except Exception as e:
            # 顯示訊息對話框給使用者確認或閱讀。
            messagebox.showerror("錯誤", f"匯出失敗：{e}")

    # =========================
    # 輔助
    # =========================

