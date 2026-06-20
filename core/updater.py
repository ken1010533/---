# 載入 subprocess 模組，用來執行 git 指令。
import subprocess
# 載入 os 模組，用來處理路徑與檢查 .git 目錄。
import os
# 載入 sys 模組，用來取得目前程式啟動資訊與 Python 執行檔。
import sys


# 定義函式：執行外部命令並收集輸出。
def 執行指令(cmd):
# 執行傳入的命令清單，並回傳 subprocess.CompletedProcess。
    return subprocess.run(
# 指定要執行的命令。
        cmd,
# 將標準輸出收集到 result.stdout。
        stdout=subprocess.PIPE,
# 將錯誤輸出收集到 result.stderr。
        stderr=subprocess.PIPE,
# 以文字模式回傳輸出，而不是 bytes。
        text=True
    )


# 定義函式：檢查目前 Git 專案是否有遠端更新。
def 檢查更新():
# 取得目前執行程式所在的資料夾，作為 repo 路徑。
    repo_path = os.path.abspath(os.path.dirname(sys.argv[0]))

# 用 try 包住整個更新流程，避免錯誤造成 UI 當掉。
    try:
        # 1️⃣ 確認是 git 專案
# 如果找不到 .git 資料夾，就代表這不是 Git 專案。
        if not os.path.exists(os.path.join(repo_path, ".git")):
# 回傳狀態文字給 UI 顯示。
            return "❌ 非 Git 專案"

        # 2️⃣ 更新遠端資訊
# 呼叫 git remote update 取得遠端分支狀態。
        執行指令(['git', 'remote', 'update'])

        # 3️⃣ 檢查狀態
# 呼叫 git status -uno 檢查目前分支是否落後遠端。
        result = 執行指令(['git', 'status', '-uno'])
# 將 git 狀態輸出轉成小寫，方便搜尋關鍵字。
        status = result.stdout.lower()

# 如果狀態文字包含 behind，代表本機落後遠端。
        if 'behind' in status:
            # 4️⃣ 抓預設分支（避免 main / master 問題）
# 取得目前所在分支名稱。
            branch_result = 執行指令(['git', 'rev-parse', '--abbrev-ref', 'HEAD'])
# 去掉換行與空白後得到分支名稱。
            branch = branch_result.stdout.strip()

            # 5️⃣ 同步
# 抓取所有遠端分支資料。
            執行指令(['git', 'fetch', '--all'])
# 強制把目前分支重設到遠端同名分支。
            執行指令(['git', 'reset', '--hard', f'origin/{branch}'])

            # 6️⃣ 重啟程式
# 更新完成後重啟目前程式。
            重啟程式()

# 回傳已更新訊息。
            return "🔄 已更新並重新啟動"

# 如果沒有落後遠端，代表目前已是最新。
        else:
# 回傳最新版本訊息。
            return "✅ 已是最新版本"

# 捕捉更新流程中的任何例外。
    except Exception as e:
        # 修正 safe.directory
# 如果 Git 報 dubious ownership，嘗試把 repo 加入 safe.directory。
        if "dubious ownership" in str(e):
# 設定 Git 全域 safe.directory。
            subprocess.run([
# git 執行檔名稱。
                'git', 'config', '--global',
# 指定要新增 safe.directory。
                '--add', 'safe.directory', repo_path
            ])
# 設定完成後重新執行檢查更新。
            return 檢查更新()

# 其他錯誤則回傳錯誤訊息。
        return f"⚠️ 更新失敗: {e}"


# 定義函式：用目前 Python 執行檔重啟程式。
def 重啟程式():
# 取得目前使用的 Python 執行檔路徑。
    python = sys.executable
# 用目前參數重新啟動程式，取代現有行程。
    os.execl(python, python, *sys.argv)
