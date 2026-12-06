
from playwright.sync_api import sync_playwright

def test_successful_login():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        # Step 1: Open website
        page.goto("https://www.saucedemo.com/")

        # Step 2: Enter username
        page.locator("#user-name").fill("standard_user")

        # Step 3: Enter password
        page.locator("#password").fill("secret_sauce")

        # Step 4: Click login
        page.locator("#login-button").click()

        # Step 5: Verify successful login
        assert page.locator(".title").inner_text() == "Products"

        print("Login Successful!")
        print("Products page displayed")

        browser.close()
