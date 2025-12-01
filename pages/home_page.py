class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://sirena.do/"

    def open(self):
        self.driver.get(self.url)

    def is_loaded(self):
        return "Ofertas" in self.driver.page_source or "Destacados" in self.driver.page_source
