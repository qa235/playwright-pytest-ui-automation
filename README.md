UI Automation Testing Project (Playwright + Pytest)
專案簡介
本專案為一個以 Playwright + Pytest 建立的 Web UI 自動化測試專案，
目標是將手動測試經驗，轉化為可維護、可重跑、具 QA 測試思維的自動化測試案例。

專案涵蓋常見 Web UI 測試情境，並特別處理 JavaScript Browser Dialog（Alert / Confirm / Prompt），
以實務 QA 角度設計測試驗證點。

使用技術
Python 3
Playwright（Sync API）
Pytest

Pytest Fixture（conftest.py）

專案結構
ui-automation-project
├─ tests
│  ├─ conftest.py
│  ├─ test_open_browser.py
│  ├─ test_login_page.py
│  ├─ test_checkboxes.py
│  ├─ test_dropdown.py
│  └─ test_alerts.py
└─ README.md

已涵蓋的測試功能
1️ 基本環境驗證:瀏覽器啟動與頁面開啟確認（Smoke Test）

2️ Login（Form Authentication）
驗證登入頁基本元素是否存在
錯誤帳密登入 → 錯誤訊息顯示
正確帳密登入 → 成功導向 Secure Area

3️ Checkboxes

驗證 Checkbox 預設狀態

勾選 / 取消勾選操作與狀態驗證

4️ Dropdown
驗證預設選項
切換 Option 並驗證選取結果

5️ JavaScript Alerts
JS Alert：驗證顯示文字並模擬使用者按 OK
JS Confirm
OK：dialog.accept() → 驗證結果顯示
Cancel：dialog.dismiss() → 驗證結果顯示
JS Prompt
輸入文字並驗證頁面回傳內容

測試架構設計（QA 重點）

使用 pytest fixture 將 browser 與 page 初始化集中於 conftest.py

測試案例僅關注「測試行為與驗證結果」
對於 Browser Dialog（Alert / Confirm / Prompt）：
不嘗試檢查 DOM（因其不存在於 DOM）
使用 page.on("dialog") 攔截事件
驗證使用者行為後的頁面回饋（如 #result）

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()

如何執行測試

1.安裝套件
pip install playwright pytest
playwright install

2.執行測試指令:pytest

專案學習與實作重點
將手動測試流程轉化為自動化測試
理解 DOM 與 Browser Dialog 的差異
正確選擇可驗證的測試觀察點（assert point）
建立可維護、可擴充的測試結構
熟悉 pytest fixture 與測試生命週期