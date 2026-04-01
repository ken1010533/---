import requests
import os
import sys
import zipfile
import shutil

# 🔧 改成你的 repo
GITHUB_API = "https://api.github.com/repos/ken1010533/---/releases/latest"
目前版本 = "1.0.0"


def 取得最新版本():
    try:
        res = requests.get(GITHUB_API)
        data = res.json()
        最新版本 = data["tag_name"].replace("v", "")
        下載網址 = data["assets"][0]["browser_download_url"]
        return 最新版本, 下載網址
    except Exception:
        return None, None


def 下載更新(url):
    print("下載更新中...")
    r = requests.get(url, stream=True)

    with open("update.zip", "wb") as f:
        for chunk in r.iter_content(1024):
            f.write(chunk)

    print("下載完成")


def 解壓更新():
    print("更新中...")

    with zipfile.ZipFile("update.zip", 'r') as zip_ref:
        zip_ref.extractall("update_temp")

    # 覆蓋檔案
    for root, dirs, files in os.walk("update_temp"):
        for file in files:
            src = os.path.join(root, file)
            dst = os.path.join(".", file)
            shutil.copy2(src, dst)

    print("更新完成")


def 檢查更新():
    最新版本, url = 取得最新版本()

    if not 最新版本:
        print("無法取得版本資訊")
        return

    if 最新版本 > 目前版本:
        print(f"發現新版本: {最新版本}")

        下載更新(url)
        解壓更新()

        print("請重新啟動程式")
        sys.exit()
    else:
        print("已是最新版本")