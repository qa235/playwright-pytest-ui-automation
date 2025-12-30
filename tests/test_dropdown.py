from playwright.sync_api import sync_playwright

def test_dropdown_default_option(page):
        page.goto("https://the-internet.herokuapp.com/dropdown")

        dropdown =page.locator("#dropdown")
        #驗證預設選項
        selected_value = dropdown.input_value()
        assert selected_value == ""



def test_dropdown_select_option_1(page):
        page.goto("https://the-internet.herokuapp.com/dropdown")

        dropdown = page.locator("#dropdown")

        dropdown.select_option("1")
        assert dropdown.input_value() == "1"



def test_dropdown_select_option_2(page):
        page.goto("https://the-internet.herokuapp.com/dropdown")

        dropdown = page.locator("#dropdown")

        dropdown.select_option("2")
        assert dropdown.input_value() == "2"





