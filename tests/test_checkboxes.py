def test_checkboxes_default_state(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")

    checkboxes = page.locator("input[type='checkbox']")

    # 第一個 checkbox 預設未勾選
    assert not checkboxes.nth(0).is_checked()

    # 第二個 checkbox 預設已勾選
    assert checkboxes.nth(1).is_checked()


def test_checkboxes_toggle(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")

    checkboxes = page.locator("input[type='checkbox']")

    # 勾選第一個
    checkboxes.nth(0).check()
    assert checkboxes.nth(0).is_checked()

    # 取消勾選第二個
    checkboxes.nth(1).uncheck()
    assert not checkboxes.nth(1).is_checked()
