# 載入模組：subprocess。
import subprocess
# 載入模組：os。
import os
# 載入模組：sys。
import sys


# 定義函式，封裝可重複呼叫的流程：def 執行指令(cmd)。
def 執行指令(cmd):
    # 回傳結果給呼叫這個函式的地方。
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

 
# 定義函式，封裝可重複呼叫的流程：def 檢查更新()。
def 檢查更新():
    # 處理檔案或資料夾路徑。
    repo_path = os.path.abspath(os.path.dirname(__file__))

    # 開始執行可能發生錯誤的程式區塊。
    try:
        # 1️⃣ 確認是 git 專案
        # 判斷條件是否成立：if not os.path.exists(os.path.join(repo_path, ".git"))。
        if not os.path.exists(os.path.join(repo_path, ".git")):
            # 在終端機輸出文字訊息。
            print("❌ 非 Git 專案，無法更新")
            # 結束目前函式。
            return

        # 在終端機輸出文字訊息。
        print("🔍 檢查更新中...")

        # 2️⃣ 更新遠端資訊
        # 執行這行程式：執行指令(['git', 'remote', 'update'])
        執行指令(['git', 'remote', 'update'])

        # 3️⃣ 檢查是否落後
        # 設定變數或屬性的值：result。
        result = 執行指令(['git', 'status', '-uno'])
        # 設定變數或屬性的值：status。
        status = result.stdout

        # 判斷條件是否成立：if 'behind' in status。
        if 'behind' in status:
            # 在終端機輸出文字訊息。
            print("🔄 發現更新，開始同步...")

            # 4️⃣ 強制同步（最穩）
            # 執行這行程式：執行指令(['git', 'fetch', '--all'])
            執行指令(['git', 'fetch', '--all'])
            # 執行這行程式：執行指令(['git', 'reset', '--hard', 'origin/main'])  # ⚠️ 如果不是 main 要改
            執行指令(['git', 'reset', '--hard', 'origin/main'])  # ⚠️ 如果不是 main 要改

            # 在終端機輸出文字訊息。
            print("✅ 更新完成，重新啟動中...")

            # 5️⃣ 自動重啟
            # 執行這行程式：os.execl(sys.executable, sys.executable, *sys.argv)
            os.execl(sys.executable, sys.executable, *sys.argv)

        # 處理前面條件都不符合的情況。
        else:
            # 在終端機輸出文字訊息。
            print("✅ 已是最新版本")

    # 捕捉錯誤並進行後續處理。
    except subprocess.CalledProcessError as e:
        # 設定變數或屬性的值：output。
        output = e.stderr if e.stderr else str(e)

        # 修正 safe.directory 問題
        # 判斷條件是否成立：if "dubious ownership" in output。
        if "dubious ownership" in output:
            # 在終端機輸出文字訊息。
            print("⚠️ 修正 Git 安全目錄...")
            # 執行外部系統指令或處理其結果。
            subprocess.run([
                # 執行這行程式：'git', 'config', '--global',
                'git', 'config', '--global',
                # 執行這行程式：'--add', 'safe.directory', repo_path
                '--add', 'safe.directory', repo_path
            # 執行這行程式：])
            ])
            # 執行這行程式：檢查更新()
            檢查更新()
        # 處理前面條件都不符合的情況。
        else:
            # 在終端機輸出文字訊息。
            print("⚠️ 更新失敗：", output)

    # 捕捉錯誤並進行後續處理。
    except Exception as e:
        # 在終端機輸出文字訊息。
        print("⚠️ 更新失敗：", e)
