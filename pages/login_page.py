from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage   # base_page.py içinden import

class LoginPage(BasePage):
    # Element tanımları
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BTN = (By.XPATH, "//button[@type='submit']")

    def login(self, username, password):
        """Kullanıcı adı ve şifre ile giriş yapar"""
        wait = WebDriverWait(self.driver, 10)

        # Elementlerin hazır olmasını bekle
        wait.until(EC.presence_of_element_located(self.USERNAME))
        wait.until(EC.presence_of_element_located(self.PASSWORD))
        wait.until(EC.element_to_be_clickable(self.LOGIN_BTN))

        # Alanları doldur ve giriş yap
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
