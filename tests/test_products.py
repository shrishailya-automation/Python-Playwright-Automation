
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_products_page(page):

    login = LoginPage(page)
    products = ProductsPage(page)

    login.open_website()

    login.enter_username("standard_user")
    login.enter_password("secret_sauce")

    login.click_login()

    assert products.verify_products_page()

    assert products.get_page_title() == "Products"

    print("Products page verified successfully!")
