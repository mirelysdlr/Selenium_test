class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://sirena.do/"

    def is_user_logged_in(self):
        page = self.driver.page_source
        return "Mi cuenta" in page or "Cerrar sesión" in page
