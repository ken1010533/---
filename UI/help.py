from tkinter import ttk


class 幫助分頁(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        ttk.Label(self, text="使用說明", font=("Arial", 14)).pack(pady=10)

        說明 = """
【功能說明】

1. 設定：選擇語言
2. 幫助：查看說明
3. 更新：檢查版本更新
        """

        ttk.Label(self, text=說明, justify="left").pack(padx=20, pady=10)