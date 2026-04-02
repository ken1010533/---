import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import json
import os
import subprocess
import platform

from PIL import Image, ImageTk
from send2trash import send2trash

from UI.settings import 設定分頁
from UI.help import 幫助分頁
from core.config import 讀取設定
from core.duplicate_finder import 找出重複圖片, 輸出Excel


def 主視窗至中(窗口):
    窗口.update_idletasks()
    螢幕寬 = 窗口.winfo_screenwidth()
    螢幕高 = 窗口.winfo_screenheight()
    視窗寬 = int(螢幕寬 * 0.9)
    視窗高 = int(螢幕高 * 0.88)
    左上x軸 = int((螢幕寬 - 視窗寬) / 2)
    左上y軸 = int((螢幕高 - 視窗高) / 2)
    窗口.geometry(f"{視窗寬}x{視窗高}+{左上x軸}+{左上y軸}")


class 主應用程式(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("圖片重複檔案管理工具")
        self.minsize(1280, 780)

        self.套用樣式()
        self.建立版面()
        主視窗至中(self)

    def 套用樣式(self):
        style = ttk.Style()

        try:
            if "vista" in style.theme_names():
                style.theme_use("vista")
            elif "clam" in style.theme_names():
                style.theme_use("clam")
        except Exception:
            pass

        style.configure("TButton", padding=(8, 6))
        style.configure("Treeview", rowheight=28)
        style.configure("Treeview.Heading", font=("Microsoft JhengHei UI", 10, "bold"))
        style.configure("狀態列.TLabel", padding=(8, 6))
        style.configure("區塊.TLabelframe", padding=10)
        style.configure("區塊.TLabelframe.Label", font=("Microsoft JhengHei UI", 10, "bold"))

    def 建立版面(self):
        主框架 = ttk.Frame(self, padding=8)
        主框架.pack(fill="both", expand=True)

        左側框架 = ttk.Frame(主框架, width=300)
        左側框架.pack(side="left", fill="y", padx=(0, 8))
        左側框架.pack_propagate(False)

        self.notebook = ttk.Notebook(左側框架)
        self.notebook.pack(fill="both", expand=True)

        self.設定頁 = 設定分頁(self.notebook, self)
        self.幫助頁 = 幫助分頁(self.notebook, self)

        self.notebook.add(self.設定頁, text="⚙ 設定")
        self.notebook.add(self.幫助頁, text="❓ 幫助")

        右側框架 = ttk.Frame(主框架)
        右側框架.pack(side="left", fill="both", expand=True)

        self.主頁面 = 主頁面區域(右側框架)
        self.主頁面.pack(fill="both", expand=True)


class 主頁面區域(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.parent = parent
        self.資料夾路徑列表 = []
        self.路徑框架列表 = []
        self.最後掃描結果 = []
        self.項目路徑對照 = {}
        self.項目群組對照 = {}
        self.掃描中 = False
        self.預覽圖片物件 = None

        self.建立介面()
        self.載入上次路徑()

    def 建立介面(self):
        上方區域 = ttk.Frame(self)
        上方區域.pack(fill="x")

        路徑管理框架 = ttk.LabelFrame(上方區域, text="📁 檔案路徑管理", style="區塊.TLabelframe")
        路徑管理框架.pack(fill="x", pady=(0, 8))

        路徑說明 = ttk.Label(
            路徑管理框架,
            text="可同時加入多個資料夾，掃描時會依序檢查所有有效路徑。"
        )
        路徑說明.pack(anchor="w", pady=(0, 8))

        路徑清單外框 = ttk.Frame(路徑管理框架)
        路徑清單外框.pack(fill="x")

        self.路徑畫布 = tk.Canvas(路徑清單外框, height=150, highlightthickness=0)
        self.路徑滾動條 = ttk.Scrollbar(路徑清單外框, orient="vertical", command=self.路徑畫布.yview)
        self.路徑畫布.configure(yscrollcommand=self.路徑滾動條.set)

        self.路徑畫布.pack(side="left", fill="both", expand=True)
        self.路徑滾動條.pack(side="right", fill="y")

        self.路徑內部框架 = ttk.Frame(self.路徑畫布)
        self.路徑畫布.create_window((0, 0), window=self.路徑內部框架, anchor="nw")

        self.路徑內部框架.bind(
            "<Configure>",
            lambda e: self.路徑畫布.configure(scrollregion=self.路徑畫布.bbox("all"))
        )

        路徑按鈕列 = ttk.Frame(路徑管理框架)
        路徑按鈕列.pack(fill="x", pady=(8, 0))
        ttk.Button(路徑按鈕列, text="➕ 新增路徑", command=self.新增路徑).pack(side="right")

        操作框架 = ttk.LabelFrame(上方區域, text="🛠 操作功能", style="區塊.TLabelframe")
        操作框架.pack(fill="x", pady=(0, 8))

        按鈕框架 = ttk.Frame(操作框架)
        按鈕框架.pack(fill="x")

        self.開始掃描按鈕 = ttk.Button(按鈕框架, text="🔍 開始掃描", command=self.開始掃描, width=14)
        self.開始掃描按鈕.pack(side="left", padx=(0, 6))

        self.開啟結果按鈕 = ttk.Button(按鈕框架, text="📂 開啟上次結果", command=self.開啟上次結果, width=16)
        self.開啟結果按鈕.pack(side="left", padx=(0, 6))

        self.預覽按鈕 = ttk.Button(按鈕框架, text="👁 外部開啟", command=self.即時預覽, width=12)
        self.預覽按鈕.pack(side="left", padx=(0, 6))

        self.匯出按鈕 = ttk.Button(按鈕框架, text="📎 匯出 Excel", command=self.匯出Excel, width=14)
        self.匯出按鈕.pack(side="left", padx=(0, 6))

        self.刪除按鈕 = ttk.Button(按鈕框架, text="🗑 移到回收桶", command=self.刪除已勾選檔案, width=14)
        self.刪除按鈕.pack(side="left", padx=(0, 6))

        self.全部勾選按鈕 = ttk.Button(按鈕框架, text="☑ 全部勾選", command=self.全部勾選, width=12)
        self.全部勾選按鈕.pack(side="left", padx=(12, 6))

        self.全部取消按鈕 = ttk.Button(按鈕框架, text="☐ 全部取消", command=self.全部取消勾選, width=12)
        self.全部取消按鈕.pack(side="left")

        進度框架 = ttk.Frame(操作框架)
        進度框架.pack(fill="x", pady=(10, 0))

        self.進度條 = ttk.Progressbar(進度框架, mode="determinate", maximum=100)
        self.進度條.pack(fill="x", pady=(0, 6))

        self.進度文字標籤 = ttk.Label(進度框架, text="尚未開始掃描")
        self.進度文字標籤.pack(anchor="w")

        中下區域 = ttk.Panedwindow(self, orient="horizontal")
        中下區域.pack(fill="both", expand=True)

        左側結果框 = ttk.Frame(中下區域)
        右側預覽框 = ttk.Frame(中下區域, width=320)

        中下區域.add(左側結果框, weight=4)
        中下區域.add(右側預覽框, weight=1)

        結果框架 = ttk.LabelFrame(左側結果框, text="📋 重複圖片結果", style="區塊.TLabelframe")
        結果框架.pack(fill="both", expand=True)

        結果上方資訊列 = ttk.Frame(結果框架)
        結果上方資訊列.pack(fill="x", pady=(0, 8))

        self.結果摘要標籤 = ttk.Label(結果上方資訊列, text="尚未開始掃描")
        self.結果摘要標籤.pack(side="left")

        self.結果樹狀框架 = ttk.Frame(結果框架)
        self.結果樹狀框架.pack(fill="both", expand=True)

        columns = ("選取", "檔案名稱", "完整路徑", "大小(KB)")
        self.tree = ttk.Treeview(
            self.結果樹狀框架,
            columns=columns,
            show="tree headings",
            selectmode="browse"
        )

        self.tree.heading("#0", text="群組")
        self.tree.heading("選取", text="刪除")
        self.tree.heading("檔案名稱", text="檔案名稱")
        self.tree.heading("完整路徑", text="完整路徑")
        self.tree.heading("大小(KB)", text="大小(KB)")

        self.tree.column("#0", width=100, anchor="w", stretch=False)
        self.tree.column("選取", width=70, anchor="center", stretch=False)
        self.tree.column("檔案名稱", width=220, anchor="w")
        self.tree.column("完整路徑", width=500, anchor="w")
        self.tree.column("大小(KB)", width=100, anchor="center", stretch=False)

        self.tree_y_scroll = ttk.Scrollbar(self.結果樹狀框架, orient="vertical", command=self.tree.yview)
        self.tree_x_scroll = ttk.Scrollbar(self.結果樹狀框架, orient="horizontal", command=self.tree.xview)

        self.tree.configure(
            yscrollcommand=self.tree_y_scroll.set,
            xscrollcommand=self.tree_x_scroll.set
        )

        self.tree.grid(row=0, column=0, sticky="nsew")
        self.tree_y_scroll.grid(row=0, column=1, sticky="ns")
        self.tree_x_scroll.grid(row=1, column=0, sticky="ew")

        self.結果樹狀框架.rowconfigure(0, weight=1)
        self.結果樹狀框架.columnconfigure(0, weight=1)

        self.tree.bind("<Button-1>", self.點擊樹狀表格)
        self.tree.bind("<<TreeviewSelect>>", self.更新右側預覽)

        預覽框架 = ttk.LabelFrame(右側預覽框, text="🖼 縮圖預覽", style="區塊.TLabelframe")
        預覽框架.pack(fill="both", expand=True)

        self.預覽圖片標籤 = ttk.Label(預覽框架, text="請在左側選擇圖片", anchor="center")
        self.預覽圖片標籤.pack(fill="both", expand=True, pady=(10, 10))

        self.預覽資訊標籤 = ttk.Label(
            預覽框架,
            text="檔名：\n路徑：\n大小：",
            justify="left"
        )
        self.預覽資訊標籤.pack(fill="x", anchor="w")

        狀態框架 = ttk.Frame(self)
        狀態框架.pack(fill="x", pady=(8, 0))

        self.狀態標籤 = ttk.Label(狀態框架, text="就緒", style="狀態列.TLabel", foreground="gray")
        self.狀態標籤.pack(side="left")

    def 新增路徑(self, 初始路徑=""):
        路徑框架 = ttk.Frame(self.路徑內部框架)
        路徑框架.pack(fill="x", pady=3)

        路徑變數 = tk.StringVar(value=初始路徑)

        輸入框 = ttk.Entry(路徑框架, textvariable=路徑變數)
        輸入框.pack(side="left", fill="x", expand=True, padx=(0, 6))

        ttk.Button(
            路徑框架,
            text="瀏覽",
            width=8,
            command=lambda: self.瀏覽資料夾(路徑變數)
        ).pack(side="left", padx=(0, 6))

        ttk.Button(
            路徑框架,
            text="刪除",
            width=8,
            command=lambda: self.刪除路徑(路徑框架, 路徑變數)
        ).pack(side="left")

        self.路徑框架列表.append(路徑框架)
        self.資料夾路徑列表.append(路徑變數)
        self.儲存路徑設定()

    def 瀏覽資料夾(self, 路徑變數):
        folder = filedialog.askdirectory()
        if folder:
            路徑變數.set(folder)
            self.儲存路徑設定()

    def 刪除路徑(self, 路徑框架, 路徑變數):
        路徑框架.destroy()

        if 路徑框架 in self.路徑框架列表:
            self.路徑框架列表.remove(路徑框架)

        if 路徑變數 in self.資料夾路徑列表:
            self.資料夾路徑列表.remove(路徑變數)

        self.儲存路徑設定()

        if not self.資料夾路徑列表:
            self.新增路徑()

    def 儲存路徑設定(self):
        路徑資料 = [v.get().strip() for v in self.資料夾路徑列表 if v.get().strip()]
        with open("last_paths.json", "w", encoding="utf-8") as f:
            json.dump(路徑資料, f, ensure_ascii=False, indent=4)

    def 載入上次路徑(self):
        if os.path.exists("last_paths.json"):
            try:
                with open("last_paths.json", "r", encoding="utf-8") as f:
                    路徑資料 = json.load(f)

                for 路徑 in 路徑資料:
                    self.新增路徑(路徑)
            except Exception:
                pass

        if not self.資料夾路徑列表:
            self.新增路徑()

    def 開始掃描(self):
        if self.掃描中:
            return

        有效路徑 = [v.get().strip() for v in self.資料夾路徑列表 if v.get().strip() and os.path.exists(v.get().strip())]

        if not 有效路徑:
            messagebox.showwarning("警告", "請至少新增一個有效的資料夾路徑")
            return

        self.掃描中 = True
        self.設定按鈕狀態(False)
        self.清空列表()
        self.最後掃描結果 = []
        self.進度條["value"] = 0
        self.進度文字標籤.config(text="準備開始掃描...")
        self.狀態標籤.config(text="掃描中，請稍候...", foreground="blue")
        self.結果摘要標籤.config(text="正在掃描資料夾...")

        threading.Thread(target=self.掃描執行, args=(有效路徑,), daemon=True).start()

    def 掃描執行(self, 路徑列表):
        try:
            所有圖片清單 = []
            for 路徑 in 路徑列表:
                for 根目錄, _, 檔案列表 in os.walk(路徑):
                    for 檔名 in 檔案列表:
                        副檔名 = os.path.splitext(檔名)[1].lower()
                        if 副檔名 in {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".tiff"}:
                            所有圖片清單.append(os.path.join(根目錄, 檔名))

            總數 = len(所有圖片清單)

            if 總數 == 0:
                self.after(0, self.顯示結果, [])
                return

            已完成 = 0
            所有重複 = []

            for 路徑 in 路徑列表:
                def 單一路徑進度回呼(目前, 該路徑總數, 目前檔案):
                    非局部目前 = 目前
                    百分比 = ((已完成 + 非局部目前) / 總數) * 100
                    self.after(0, self.更新掃描進度, 已完成 + 非局部目前, 總數, 百分比, 目前檔案)

                重複組 = 找出重複圖片(路徑, 進度回呼=單一路徑進度回呼)
                if 重複組:
                    所有重複.extend(重複組)

                該路徑圖片數 = 0
                for 根目錄, _, 檔案列表 in os.walk(路徑):
                    for 檔名 in 檔案列表:
                        副檔名 = os.path.splitext(檔名)[1].lower()
                        if 副檔名 in {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".tiff"}:
                            該路徑圖片數 += 1
                已完成 += 該路徑圖片數

            self.最後掃描結果 = 所有重複
            self.after(0, self.顯示結果, 所有重複)

        except Exception as e:
            self.after(0, self.顯示錯誤, str(e))

    def 更新掃描進度(self, 目前, 總數, 百分比, 目前檔案):
        self.進度條["value"] = 百分比
        檔名 = os.path.basename(目前檔案) if 目前檔案 else ""
        self.進度文字標籤.config(
            text=f"掃描進度：{目前}/{總數}（{百分比:.1f}%）  目前檔案：{檔名}"
        )
        self.狀態標籤.config(
            text=f"掃描中：{目前}/{總數}（{百分比:.1f}%）",
            foreground="blue"
        )

    def 顯示結果(self, 重複組):
        self.掃描結束()

        if not 重複組:
            self.狀態標籤.config(text="沒有發現重複圖片", foreground="green")
            self.結果摘要標籤.config(text="本次掃描沒有發現重複圖片")
            self.進度文字標籤.config(text="掃描完成：沒有發現重複圖片")
            return

        總可刪除數 = 0

        for 索引, 路徑列表 in enumerate(重複組, start=1):
            父項目 = self.tree.insert(
                "",
                "end",
                text=f"群組 {索引}",
                open=True,
                values=("", "", "保留第 1 個，以下是可刪除項目", "")
            )

            for 路徑 in 路徑列表[1:]:
                檔名 = os.path.basename(路徑)
                大小 = self.取得檔案大小KB(路徑)

                子項目 = self.tree.insert(
                    父項目,
                    "end",
                    values=("☐", 檔名, 路徑, 大小)
                )

                self.項目路徑對照[子項目] = 路徑
                總可刪除數 += 1

        self.狀態標籤.config(
            text=f"找到 {len(重複組)} 組重複，共 {總可刪除數} 個可刪除檔案",
            foreground="black"
        )
        self.結果摘要標籤.config(
            text=f"掃描完成：共 {len(重複組)} 組重複，{總可刪除數} 個可刪除項目"
        )
        self.進度條["value"] = 100
        self.進度文字標籤.config(text="掃描完成")
        self.儲存掃描結果(重複組)

    def 掃描結束(self):
        self.掃描中 = False
        self.設定按鈕狀態(True)

    def 顯示錯誤(self, 錯誤訊息):
        self.掃描結束()
        self.狀態標籤.config(text="掃描失敗", foreground="red")
        self.結果摘要標籤.config(text="掃描失敗，請檢查錯誤訊息")
        self.進度文字標籤.config(text="掃描失敗")
        messagebox.showerror("錯誤", 錯誤訊息)

    def 設定按鈕狀態(self, 啟用):
        狀態 = "normal" if 啟用 else "disabled"

        self.開始掃描按鈕.config(state=狀態)
        self.開啟結果按鈕.config(state=狀態)
        self.預覽按鈕.config(state=狀態)
        self.匯出按鈕.config(state=狀態)
        self.刪除按鈕.config(state=狀態)
        self.全部勾選按鈕.config(state=狀態)
        self.全部取消按鈕.config(state=狀態)

    def 儲存掃描結果(self, 重複組):
        可刪除路徑 = []
        for 組 in 重複組:
            if len(組) > 1:
                可刪除路徑.extend(組[1:])

        with open("last_scan_result.json", "w", encoding="utf-8") as f:
            json.dump(可刪除路徑, f, ensure_ascii=False, indent=4)

    def 開啟上次結果(self):
        if not os.path.exists("last_scan_result.json"):
            messagebox.showinfo("提示", "沒有上一次的掃描結果")
            return

        try:
            with open("last_scan_result.json", "r", encoding="utf-8") as f:
                路徑列表 = json.load(f)
        except Exception as e:
            messagebox.showerror("錯誤", f"讀取上次結果失敗：{e}")
            return

        if not 路徑列表:
            messagebox.showinfo("提示", "上一次掃描結果為空")
            return

        self.清空列表()

        父項目 = self.tree.insert(
            "",
            "end",
            text="上次結果",
            open=True,
            values=("", "", "以下為上次掃描留下的可刪除項目", "")
        )

        載入數量 = 0
        for 路徑 in 路徑列表:
            if os.path.exists(路徑):
                檔名 = os.path.basename(路徑)
                大小 = self.取得檔案大小KB(路徑)

                子項目 = self.tree.insert(
                    父項目,
                    "end",
                    values=("☐", 檔名, 路徑, 大小)
                )

                self.項目路徑對照[子項目] = 路徑
                載入數量 += 1

        self.狀態標籤.config(text=f"已載入上次掃描結果，共 {載入數量} 個檔案", foreground="black")
        self.結果摘要標籤.config(text=f"已載入上次掃描結果：{載入數量} 個檔案")

    def 點擊樹狀表格(self, event):
        區域 = self.tree.identify("region", event.x, event.y)
        欄位 = self.tree.identify_column(event.x)
        項目 = self.tree.identify_row(event.y)

        if not 項目:
            return

        if 區域 == "cell" and 欄位 == "#1":
            if 項目 in self.項目路徑對照:
                self.切換勾選狀態(項目)
                return "break"

    def 切換勾選狀態(self, 項目):
        值 = list(self.tree.item(項目, "values"))
        if not 值:
            return

        值[0] = "☑" if 值[0] == "☐" else "☐"
        self.tree.item(項目, values=值)

    def 全部勾選(self):
        for 項目 in self.項目路徑對照.keys():
            值 = list(self.tree.item(項目, "values"))
            值[0] = "☑"
            self.tree.item(項目, values=值)

    def 全部取消勾選(self):
        for 項目 in self.項目路徑對照.keys():
            值 = list(self.tree.item(項目, "values"))
            值[0] = "☐"
            self.tree.item(項目, values=值)

    def 取得已勾選項目(self):
        已勾選 = []
        for 項目, 路徑 in self.項目路徑對照.items():
            值 = self.tree.item(項目, "values")
            if 值 and 值[0] == "☑":
                已勾選.append((項目, 路徑))
        return 已勾選

    def 更新右側預覽(self, event=None):
        選中項目 = self.tree.selection()
        if not 選中項目:
            return

        項目ID = 選中項目[0]
        路徑 = self.項目路徑對照.get(項目ID)

        if not 路徑 or not os.path.exists(路徑):
            self.預覽圖片標籤.config(image="", text="請在左側選擇圖片")
            self.預覽資訊標籤.config(text="檔名：\n路徑：\n大小：")
            self.預覽圖片物件 = None
            return

        try:
            圖片 = Image.open(路徑)
            圖片.thumbnail((280, 280))
            self.預覽圖片物件 = ImageTk.PhotoImage(圖片)

            self.預覽圖片標籤.config(image=self.預覽圖片物件, text="")

            檔名 = os.path.basename(路徑)
            大小 = self.取得檔案大小KB(路徑)

            self.預覽資訊標籤.config(
                text=f"檔名：{檔名}\n路徑：{路徑}\n大小：{大小} KB"
            )
        except Exception as e:
            self.預覽圖片標籤.config(image="", text="無法預覽此圖片")
            self.預覽資訊標籤.config(text=f"檔案：{路徑}\n錯誤：{e}")
            self.預覽圖片物件 = None

    def 即時預覽(self):
        選中項目 = self.tree.selection()
        if not 選中項目:
            messagebox.showinfo("提示", "請先點選要開啟的圖片檔案")
            return

        項目ID = 選中項目[0]
        路徑 = self.項目路徑對照.get(項目ID)

        if not 路徑:
            messagebox.showinfo("提示", "請選擇實際檔案項目，而不是群組標題")
            return

        if not os.path.exists(路徑):
            messagebox.showerror("錯誤", "檔案不存在")
            return

        try:
            if platform.system() == "Windows":
                os.startfile(路徑)
            elif platform.system() == "Darwin":
                subprocess.call(["open", 路徑])
            else:
                subprocess.call(["xdg-open", 路徑])
        except Exception as e:
            messagebox.showerror("錯誤", f"無法開啟檔案：{e}")

    def 刪除已勾選檔案(self):
        已勾選 = self.取得已勾選項目()

        if not 已勾選:
            messagebox.showinfo("提示", "請先勾選要移到回收桶的檔案")
            return

        允許刪除 = True
        try:
            設定資料 = 讀取設定()
            if isinstance(設定資料, dict):
                允許刪除 = 設定資料.get("允許刪除重複檔案", True)
        except Exception:
            pass

        if not 允許刪除:
            messagebox.showwarning("警告", "目前設定不允許刪除重複檔案，請先到設定頁啟用。")
            return

        確認 = messagebox.askyesno(
            "確認移到回收桶",
            f"共勾選 {len(已勾選)} 個檔案。\n\n確定要移到回收桶嗎？"
        )
        if not 確認:
            return

        成功數 = 0
        失敗清單 = []

        for 項目ID, 路徑 in 已勾選:
            try:
                正規路徑 = os.path.normpath(os.path.abspath(路徑))

                if os.path.exists(正規路徑):
                    send2trash(正規路徑)
                else:
                    raise FileNotFoundError(f"找不到檔案：{正規路徑}")

                if self.tree.exists(項目ID):
                    父項目 = self.tree.parent(項目ID)
                    self.tree.delete(項目ID)

                    if 項目ID in self.項目路徑對照:
                        del self.項目路徑對照[項目ID]

                    if 父項目 and self.tree.exists(父項目):
                        if len(self.tree.get_children(父項目)) == 0:
                            self.tree.delete(父項目)

                成功數 += 1

            except Exception as e:
                失敗清單.append(f"{路徑}\n原因：{e}")

        self.更新結果摘要()
        self.清空預覽()

        if 失敗清單:
            messagebox.showwarning(
                "部分處理失敗",
                f"成功移到回收桶 {成功數} 個檔案。\n\n以下檔案處理失敗：\n\n" + "\n\n".join(失敗清單[:5])
            )
        else:
            messagebox.showinfo("完成", f"已成功移到回收桶 {成功數} 個檔案")

    def 匯出Excel(self):
        if not self.最後掃描結果:
            messagebox.showinfo("提示", "沒有掃描結果可匯出，請先執行「開始掃描」")
            return

        try:
            輸出Excel(self.最後掃描結果)
            messagebox.showinfo("成功", "Excel 已輸出並自動開啟")
        except Exception as e:
            messagebox.showerror("錯誤", f"匯出失敗：{e}")

    def 取得檔案大小KB(self, 路徑):
        try:
            return round(os.path.getsize(路徑) / 1024, 1)
        except Exception:
            return 0

    def 清空列表(self):
        for 項目 in self.tree.get_children():
            self.tree.delete(項目)

        self.項目路徑對照.clear()
        self.項目群組對照.clear()
        self.結果摘要標籤.config(text="尚未開始掃描")
        self.清空預覽()

    def 清空預覽(self):
        self.預覽圖片標籤.config(image="", text="請在左側選擇圖片")
        self.預覽資訊標籤.config(text="檔名：\n路徑：\n大小：")
        self.預覽圖片物件 = None

    def 更新結果摘要(self):
        群組數 = 0
        檔案數 = 0

        for 項目 in self.tree.get_children():
            群組數 += 1
            檔案數 += len(self.tree.get_children(項目))

        if 群組數 == 0 and 檔案數 == 0:
            self.結果摘要標籤.config(text="目前沒有結果項目")
            self.狀態標籤.config(text="列表已更新", foreground="black")
        else:
            self.結果摘要標籤.config(text=f"目前剩餘 {群組數} 組，{檔案數} 個項目")
            self.狀態標籤.config(text=f"目前剩餘 {群組數} 組，{檔案數} 個可處理檔案", foreground="black")


if __name__ == "__main__":
    app = 主應用程式()
    app.mainloop()