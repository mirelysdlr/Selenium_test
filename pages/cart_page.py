class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://sirena.do/cart"

    def open(self):
        self.driver.get(self.url)

    def has_products(self):
        page = self.driver.page_source
        return "Subtotal" in page or "Remove" in page

    def count_products(self):
        page = self.driver.page_source
        return page.count("Remove")

    def is_empty(self):
        page = self.driver.page_source
        return "Tu carrito está vacío" in page or "Carrito vacío" in page
