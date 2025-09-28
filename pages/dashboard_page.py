# pages/dashboard_page.py
from selenium.webdriver.common.by import By
from pages.base_page import BasePage  # dosya adına göre düzelt

class DashboardPage(BasePage):
    DASHBOARD_HEADER = (By.XPATH, "//h6[text()='Dashboard']")

    def wait_for_loaded(self):
        self.wait_visible(self.DASHBOARD_HEADER)
