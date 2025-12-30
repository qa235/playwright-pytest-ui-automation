from playwright.sync_api import sync_playwright


def test_login_page_elements_and_error_messages():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        #step1 開啟登入頁
        page.goto("https://the-internet.herokuapp.com/login")
        #step2 驗證頁面
        assert page.locator("h2").inner_text()=="Login Page"
        assert page.locator("#username").is_visible()
        assert page.locator("#password").is_visible()
        assert page.locator("button[type='submit']").is_visible()

        browser.close()


def test_login_with_invalid_credentials(page):
        page.goto("https://the-internet.herokuapp.com/login")
        page.fill("#username", "tomsmith")
        page.fill("#password", "SuperSecretPassword!")
        page.click("button[type='submit']")

        success = page.locator("#flash")
        assert success.is_visible()
        assert "You logged into a secure area!" in success.inner_text()

        # 驗證成功後 URL
        assert "/secure" in page.url

 


