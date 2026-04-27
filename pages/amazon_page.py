from playwright.sync_api import Page


class AmazonPage:

    def __init__(self, page: Page):
        self.page = page

    def open_amazon(self):
        self.page.goto("https://www.amazon.com", timeout=60000)

    def search_product(self, product_name):
        self.page.fill("#twotabsearchtextbox", product_name)
        self.page.press("#twotabsearchtextbox", "Enter")

        # stable wait
        self.page.wait_for_selector("body", timeout=10000)

    def select_first_product(self):
        self.page.wait_for_timeout(3000)

        # SAFE fallback selectors
        selectors = [
            "h2 a",
            "div.s-main-slot h2 a",
            "a.a-link-normal.s-no-outline"
        ]

        for sel in selectors:
            items = self.page.locator(sel)
            if items.count() > 0:
                items.first.click()
                return

        raise Exception("No product found (Amazon layout changed or blocked)")

    def get_price(self):
        try:
            self.page.wait_for_timeout(3000)

            price = self.page.locator(".a-price .a-offscreen").first.text_content()
            return price if price else "Price not found"
        except:
            return "Price not found"

    def add_to_cart(self):
        try:
            self.page.wait_for_selector("#add-to-cart-button", timeout=8000)
            self.page.click("#add-to-cart-button")
        except:
            print("Add to cart not available")