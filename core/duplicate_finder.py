import os
import hashlib
from collections import defaultdict

try:
    from openpyxl import Workbook
except ImportError:
    Workbook = None


# =========================
# 支援副檔名
# =========================
圖片副檔名集合 = {
    ".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".tiff"
}

影片副檔名集合 = {
    ".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm", ".m4v", ".mpeg", ".mpg"
}

支援副檔名集合 = 圖片副檔名集合 | 影片副檔名集合


# =========================
# 檔案類型判斷
# =========================
def 是支援檔案(檔名):
    副檔名 = os.path.splitext(檔名)[1].lower()
    return 副檔名 in 支援副檔名集合


def 取得檔案類型(檔案路徑):
    副檔名 = os.path.splitext(檔案路徑)[1].lower()

    if 副檔名 in 圖片副檔名集合:
        return "圖片"
    elif 副檔名 in 影片副檔名集合:
        return "影片"
    return "未知"


# =========================
# 掃描檔案
# =========================
def 取得資料夾內所有支援檔案路徑(資料夾路徑):
    檔案路徑列表 = []

    for 根目錄, _, 檔案列表 in os.walk(資料夾路徑):
        for 檔名 in 檔案列表:
            if 是支援檔案(檔名):
                完整路徑 = os.path.normpath(os.path.abspath(os.path.join(根目錄, 檔名)))
                檔案路徑列表.append(完整路徑)

    return 檔案路徑列表


# =========================
# 計算雜湊
# =========================
def 計算檔案雜湊值(檔案路徑, 區塊大小=1024 * 1024):
    雜湊物件 = hashlib.md5()

    with open(檔案路徑, "rb") as 檔案:
        while True:
            資料 = 檔案.read(區塊大小)
            if not 資料:
                break
            雜湊物件.update(資料)

    return 雜湊物件.hexdigest()


# =========================
# 找出重複檔案
# =========================
def 找出重複檔案(資料夾路徑, 進度回呼=None):
    """
    回傳格式：
    [
        [保留檔案, 重複檔案1, 重複檔案2],
        [保留檔案, 重複檔案1]
    ]

    進度回呼格式：
    進度回呼(目前數量, 總數, 目前檔案路徑)
    """

    檔案路徑列表 = 取得資料夾內所有支援檔案路徑(資料夾路徑)
    總數 = len(檔案路徑列表)

    雜湊分組 = defaultdict(list)

    for 索引, 檔案路徑 in enumerate(檔案路徑列表, start=1):
        try:
            雜湊值 = 計算檔案雜湊值(檔案路徑)
            雜湊分組[雜湊值].append(檔案路徑)
        except Exception:
            pass

        if 進度回呼:
            進度回呼(索引, 總數, 檔案路徑)

    重複組列表 = []

    for 路徑列表 in 雜湊分組.values():
        if len(路徑列表) > 1:
            重複組列表.append(路徑列表)

    return 重複組列表


# 為了相容你原本 UI 的函式名稱
def 找出重複圖片(資料夾路徑, 進度回呼=None):
    return 找出重複檔案(資料夾路徑, 進度回呼=進度回呼)


# =========================
# 匯出 Excel
# =========================
def 輸出Excel(重複組列表, 輸出檔名="重複檔案掃描結果.xlsx"):
    if Workbook is None:
        raise ImportError("請先安裝 openpyxl：pip install openpyxl")

    工作簿 = Workbook()
    工作表 = 工作簿.active
    工作表.title = "重複檔案結果"

    工作表.append(["群組", "檔案類型", "是否保留", "檔案名稱", "完整路徑", "大小(KB)"])

    for 群組索引, 路徑列表 in enumerate(重複組列表, start=1):
        for 檔案索引, 路徑 in enumerate(路徑列表):
            是否保留 = "保留" if 檔案索引 == 0 else "可刪除"
            檔案類型 = 取得檔案類型(路徑)
            檔名 = os.path.basename(路徑)

            try:
                大小KB = round(os.path.getsize(路徑) / 1024, 1)
            except Exception:
                大小KB = 0

            工作表.append([群組索引, 檔案類型, 是否保留, 檔名, 路徑, 大小KB])

    工作簿.save(輸出檔名)

    try:
        if os.name == "nt":
            os.startfile(輸出檔名)
    except Exception:
        pass