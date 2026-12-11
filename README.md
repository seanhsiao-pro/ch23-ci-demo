# 第 23–24 章 示範檔案

## 檔案
- `.github/workflows/ci.yml`：GitHub Actions 設定檔（靜態分析 ruff ＋ 單元測試 pytest）
- `price.py`、`test_price.py`：上週的折扣範例與單元測試
- `feature.py`、`test_feature.py`：功能旗標範例
- `refund_bug.py.txt`：示範用，含打錯字的變數 `reasn`（示範時改名為 `refund.py` 加入 PR；副檔名為 .txt，所以平常不會被 ruff 檢查）

## 本機執行
    pip install pytest ruff
    ruff check .
    pytest -q

## 課堂示範步驟（Part 3）
1. 在 GitHub 建立一個「公開」repository，把本資料夾推上去，打開 Actions 頁面，看到綠勾勾。
2. （可選）Settings → Branches → 新增分支保護規則給 main，勾選 Require status checks to pass before merging，並勾選對管理員也套用。
3. 開新分支：`git switch -c add-refund`，把 refund_bug.py.txt 改名為 refund.py，commit、push，開 Pull Request。
4. PR 上 Actions 執行：pytest 通過，但「靜態分析（ruff）」那一步失敗，顯示 F821 Undefined name `reasn`。
5. 把 `reasn` 改成 `reason`，commit、push，Actions 自動重跑變綠，即可合併。
