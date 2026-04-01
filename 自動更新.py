import requests
import os
import hashlib

GITHUB_API = "https://api.github.com/repos/ken1010533/---/releases/latest"

本地檔案 = "app.exe"   # 你的主程式
下載檔案 = "update.exe"


def 計算檔案hash(路徑):
    h = hashlib.md5()
    with open(路徑, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()


def 取得下載網址():
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(GITHUB_API, headers=headers)
    data = res.json()
    return data["assets"][0]["browser_download_url"]


def 下載檔案(url):
    r = requests.get(url, stream=True)
    with open(下載檔案, "wb") as f:
        for chunk in r.iter_content(1024):
            f.write(chunk)


def 檢查更新():
    try:
        url = 取得下載網址()
    except:
        print("無法取得更新")
        return

    print("檢查更新中...")

    # 如果本地沒有檔案 → 直接下載
    if not os.path.exists(本地檔案):
        下載檔案(url)
        os.rename(下載檔案, 本地檔案)
        print("首次下載完成")
        return

    # 下載新版本
    下載檔案(url)

    # 比較 hash
    本地hash = 計算檔案hash(本地檔案)
    新hash = 計算檔案hash(下載檔案)

    if 本地hash != 新hash:
        print("發現更新，正在替換...")

        os.remove(本地檔案)
        os.rename(下載檔案, 本地檔案)

        print("更新完成，請重新啟動")
        os._exit(0)
    else:
        os.remove(下載檔案)
        print("已是最新版本")