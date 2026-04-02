import os
import hashlib
from collections import defaultdict


def 取得多個資料夾內所有檔案路徑(資料夾路徑列表, 是否取消=None):
    檔案列表 = []

    for 資料夾 in 資料夾路徑列表:
        for 根目錄, _, 檔案們 in os.walk(資料夾):
            if 是否取消 and 是否取消():
                return None

            for 檔名 in 檔案們:
                完整路徑 = os.path.normpath(os.path.abspath(os.path.join(根目錄, 檔名)))
                檔案列表.append(完整路徑)

    return 檔案列表


def 計算檔案雜湊值(檔案路徑, 區塊大小=1024 * 1024, 是否取消=None):
    md5 = hashlib.md5()

    with open(檔案路徑, "rb") as f:
        while True:
            if 是否取消 and 是否取消():
                return None

            data = f.read(區塊大小)
            if not data:
                break
            md5.update(data)

    return md5.hexdigest()


def 找出重複檔案(資料夾路徑列表, 進度回呼=None, 是否取消=None):
    """
    回傳：
    [
        [檔案1, 檔案2, 檔案3],
        [檔案A, 檔案B]
    ]
    """

    所有檔案 = 取得多個資料夾內所有檔案路徑(資料夾路徑列表, 是否取消)
    if 所有檔案 is None:
        return None

    總數 = len(所有檔案)

    # ===== 1️⃣ 先用「檔案大小」分組（效能關鍵）
    大小分組 = defaultdict(list)

    for 路徑 in 所有檔案:
        if 是否取消 and 是否取消():
            return None

        try:
            size = os.path.getsize(路徑)
            大小分組[size].append(路徑)
        except:
            continue

    # ===== 2️⃣ 再做 hash
    雜湊分組 = defaultdict(list)
    已處理 = 0

    for 同大小列表 in 大小分組.values():

        # 只有一個 → 不可能重複
        if len(同大小列表) < 2:
            已處理 += len(同大小列表)
            continue

        for 路徑 in 同大小列表:
            if 是否取消 and 是否取消():
                return None

            try:
                h = 計算檔案雜湊值(路徑, 是否取消=是否取消)
                if h is None:
                    return None

                雜湊分組[h].append(路徑)

            except:
                pass

            已處理 += 1

            if 進度回呼:
                進度回呼(已處理, 總數, 路徑)

    # ===== 3️⃣ 整理結果
    結果 = []

    for group in 雜湊分組.values():
        if len(group) > 1:
            結果.append(group)

    return 結果