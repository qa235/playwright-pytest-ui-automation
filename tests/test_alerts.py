def test_js_alert_accept(page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # 註冊 dialog 監聽（一定要在 click 前）
    def handle_dialog(dialog):
        assert dialog.type == "alert"
        assert dialog.message == "I am a JS Alert"
        dialog.accept()

    page.on("dialog", handle_dialog)

    page.click("button:has-text('Click for JS Alert')")

    result = page.locator("#result")
    assert "You successfully clicked an alert" in result.inner_text()




def test_js_confirm_accept(page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    def handle_dialog(dialog):
        assert dialog.type == "confirm"
        assert dialog.message == "I am a JS Confirm"
        dialog.accept()

    page.on("dialog", handle_dialog)

    page.click("button:has-text('Click for JS Confirm')")

    result = page.locator("#result")
    assert "You clicked: Ok" in result.inner_text()


def test_js_confirm_cancel_accept(page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    def handle_dialog(dialog):
        assert dialog.type == "confirm"
        assert dialog.message == "I am a JS Confirm"
        dialog.dismiss()

    page.on("dialog", handle_dialog)

    page.click("button:has-text('Click for JS Confirm')")

    result = page.locator("#result")
    assert "You clicked: Cancel" in result.inner_text()


def test_js_prompt_input_text(page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    def handle_dialog(dialog):
        assert dialog.type == "prompt"
        assert dialog.message == "I am a JS prompt"
        dialog.accept("Playwright Test")

    page.on("dialog", handle_dialog)

    page.click("button:has-text('Click for JS Prompt')")

    result = page.locator("#result")
    assert "You entered: Playwright Test" in result.inner_text()
 
 
 
 
