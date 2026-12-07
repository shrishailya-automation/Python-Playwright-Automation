
def test_screenshot_demo(page):

    page.goto("https://www.saucedemo.com/")

    # Intentional failure for screenshot verification
    assert page.title() == "Wrong Title"
