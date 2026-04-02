import tkinter as tk
from tkinter import ttk

from UI.settings import 設定分頁
from UI.help import 幫助分頁
from UI.update import 更新分頁


class 主應用程式(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("我的應用程式")
        self.geometry("500x400")

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True)

        # 建立分頁
        self.設定頁 = 設定分頁(self.notebook)
        self.幫助頁 = 幫助分頁(self.notebook)
        self.更新頁 = 更新分頁(self.notebook)

        # 加入
        self.notebook.add(self.設定頁, text="設定")
        self.notebook.add(self.幫助頁, text="幫助")
        self.notebook.add(self.更新頁, text="更新")


if __name__ == "__main__":
    app = 主應用程式()
    app.mainloop()