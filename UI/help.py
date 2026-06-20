# 標示此檔案是 UI/help.py，負責建立左側幫助說明區塊。
# UI/help.py
# 從 tkinter 載入 ttk 元件，用來建立 Frame、Label 等介面元件。
from tkinter import ttk


# 定義幫助分頁類別，繼承 ttk.Frame，讓它可以被嵌入主視窗。
class 幫助分頁(ttk.Frame):
# 初始化幫助分頁，parent 是父容器，main_app 是主應用程式參考。
    def __init__(self, parent, main_app):
# 呼叫父類別初始化，建立 Frame 基礎功能。
        super().__init__(parent)
# 保存主應用程式參考，未來若需要切換頁面可使用。
        self.main_app = main_app  # 儲存主應用程式參考

# 建立幫助區標題文字。
        ttk.Label(self, text="使用說明", font=("Arial", 14)).pack(pady=10)

# 建立多行說明文字，顯示操作步驟與注意事項。
        說明 = """
【使用步驟】

1. 新增要掃描的資料夾路徑
2. 點擊「開始掃描」找出重複圖片、影片
3. 勾選要刪除的檔案
4. 點擊「刪除選取的重複檔案」

【注意事項】
- 刪除的檔案無法復原，請謹慎操作
        """

# 將說明文字放到畫面上，並靠左對齊。
        ttk.Label(self, text=說明, justify="left").pack(padx=20, pady=10)

# 下方保留的返回首頁按鈕，目前沒有啟用。
        # ttk.Button(self, text="返回首頁",
# 返回首頁按鈕的原本切頁動作，目前一併註解保留。
        #            command=lambda: self.main_app.notebook.select(0)).pack(pady=10)
