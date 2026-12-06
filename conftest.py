
import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def browser():

    # CI environment मध्ये headless browser वापरेल
    headless = os.getenv("CI", "false").lower() == "true"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)

        yield browser

        browser.close()


@pytest.fixture
def page(browser):

    page = browser.new_page()

    yield page

    page.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        page = item.funcargs.get("page")

        if page:
            Path("screenshots").mkdir(exist_ok=True)

            screenshot_path = (
                Path("screenshots") / f"{item.name}.png"
            )

            try:
                page.screenshot(
                    path=str(screenshot_path),
                    full_page=True
                )
                print(f"Screenshot saved: {screenshot_path}")

            except Exception as error:
                print(f"Screenshot failed: {error}")
