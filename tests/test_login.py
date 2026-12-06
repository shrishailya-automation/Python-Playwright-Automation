
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_successful_login(page):

    login = LoginPage(page)
    products = ProductsPage(page)

    # Open website
    login.open_website()

    # Enter credentials
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")

    # Click login
    login.click_login()

    # Validate login
    assert products.get_page_title() == "Products"

    print("Login Successful!")


def test_invalid_login(page):

    login = LoginPage(page)

    login.open_website()

    login.enter_username("invalid_user")
    login.enter_password("wrong_password")

    login.click_login()

    # Validate error message
    error = page.locator("[data-test='error']")

    assert error.is_visible()

    print("Invalid login validation successful!")
