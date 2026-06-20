# 從其他模組載入需要的功能：from tkinter import ttk, messagebox。
from tkinter import ttk, messagebox
# 載入模組：threading。
import threading

# 從其他模組載入需要的功能：from core.updater import 檢查更新。
from core.updater import 檢查更新


# 定義類別，集中管理相關資料與方法：class 更新分頁(ttk.Frame)。
class 更新分頁(ttk.Frame):
    # 定義函式，封裝可重複呼叫的流程：def __init__(self, parent, notebook)。
    def __init__(self, parent, notebook):
        # 執行這行程式：super().__init__(parent)
        super().__init__(parent)
        # 設定變數或屬性的值：self.notebook。
        self.notebook = notebook

        # 標題
        # 把介面元件放到畫面上。
        ttk.Label(self, text="版本：1.0.0", font=("Arial", 12)).pack(pady=10)

        # 狀態文字
        # 設定變數或屬性的值：self.狀態文字。
        self.狀態文字 = ttk.Label(self, text="尚未檢查更新")
        # 把介面元件放到畫面上。
        self.狀態文字.pack(pady=5)

        # 按鈕
        # 把介面元件放到畫面上。
        ttk.Button(self, text="檢查更新", command=self.開始檢查).pack(pady=10)

        # 執行這行程式：ttk.Button(
        ttk.Button(
            # 執行這行程式：self,
            self,
            # 設定變數或屬性的值：text。
            text="返回首頁",
            # 設定變數或屬性的值：command。
            command=lambda: self.notebook.select(0)
        # 把介面元件放到畫面上。
        ).pack(pady=10)

    # =========================
    # 開始檢查（避免卡 UI）
    # =========================
    # 定義函式，封裝可重複呼叫的流程：def 開始檢查(self)。
    def 開始檢查(self):
        # 更新介面元件的顯示或狀態設定。
        self.狀態文字.config(text="🔍 檢查更新中...")
        # 設定變數或屬性的值：threading.Thread(target。
        threading.Thread(target=self.檢查更新執行, daemon=True).start()

    # =========================
    # 真正執行更新
    # =========================
    # 定義函式，封裝可重複呼叫的流程：def 檢查更新執行(self)。
    def 檢查更新執行(self):
        # 設定變數或屬性的值：結果。
        結果 = 檢查更新()

        # 回到主執行緒更新 UI
        self.after(0, self.顯示結果, 結果)

    # =========================
    # 顯示結果
    # =========================
    # 定義函式，封裝可重複呼叫的流程：def 顯示結果(self, 結果)。
    def 顯示結果(self, 結果):
        # 更新介面元件的顯示或狀態設定。
        self.狀態文字.config(text=結果)

        # 彈出提示
        # 執行這行程式：messagebox.showinfo("更新結果", 結果)
        messagebox.showinfo("更新結果", 結果)
