import pytest
from playwright.sync_api import sync_playwright
from pages.amazon_page import AmazonPage


@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
        )

        page = context.new_page()
        yield page

        browser.close()


def test_search_iphone(page):
    amazon = AmazonPage(page)

    amazon.open_amazon()
    amazon.search_product("iPhone")

    with page.context.expect_page() as new_page_info:
        amazon.select_first_product()

    new_page = new_page_info.value
    amazon = AmazonPage(new_page)

    price = amazon.get_price()
    print("iPhone Price:", price)

    amazon.add_to_cart()


def test_search_galaxy(page):
    amazon = AmazonPage(page)

    amazon.open_amazon()
    amazon.search_product("Samsung Galaxy")

    with page.context.expect_page() as new_page_info:
        amazon.select_first_product()

    new_page = new_page_info.value
    amazon = AmazonPage(new_page)

    price = amazon.get_price()
    print("Galaxy Price:", price)

    amazon.add_to_cart()