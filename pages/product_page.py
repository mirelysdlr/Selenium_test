class ProductPage:
    def __init__(self, driver):
        self.driver = driver

    def is_product_page(self):
        page = self.driver.page_source
        return "Agregar al carrito" in page or "Añadir al carrito" in page
