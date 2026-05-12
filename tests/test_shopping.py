from playwright.sync_api import sync_playwright

from pages.login_page import LoginPage

from utils.data import username, password


def test_login():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)

        login.open_website()

        page.wait_for_timeout(3000)

        login.login(username, password)

        page.wait_for_timeout(5000)

        browser.close()