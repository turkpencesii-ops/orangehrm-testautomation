from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

class PimPage(BasePage):
    # Menü / sekmeler
    MENU_PIM   = (By.XPATH, "//span[normalize-space()='PIM']")
    TAB_ADD    = (By.XPATH, "//a[text()='Add Employee']")
    TAB_LIST   = (By.XPATH, "//a[text()='Employee List']")

    # Add Employee formu
    FIRST_NAME = (By.NAME, "firstName")
    LAST_NAME  = (By.NAME, "lastName")
    EMP_ID_INP = (By.XPATH, "//label[.='Employee Id']/../following-sibling::div/input")
    SAVE_BTN   = (By.XPATH, "//button[@type='submit']")

    # Liste/Arama
    EMP_ID_FLT = (By.XPATH, "//form//label[.='Employee Id']/../following-sibling::div//input")
    SEARCH_BTN = (By.XPATH, "//button[normalize-space()='Search']")
    ROW_GROUP  = (By.XPATH, "//div[contains(@class,'orangehrm-container')]//div[@role='rowgroup']")

    def open_add_employee(self):

        self.click(self.MENU_PIM)
        self.click(self.TAB_ADD)
        self.wait_visible(self.FIRST_NAME)

    def add_employee(self, first_name, last_name):
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        emp_id = self.wait_visible(self.EMP_ID_INP).get_attribute("value")
        self.click(self.SAVE_BTN)
        # Kayıttan sonra Personal Details başlığı gelsin
        self.wait_visible((By.XPATH, "//h6[normalize-space()='Personal Details']"))
        return emp_id

    def open_employee_list(self):
        self.click(self.MENU_PIM)
        self.click(self.TAB_LIST)
        self.wait_visible(self.SEARCH_BTN)

    def search_by_employee_id(self, emp_id):
        self.type_text(self.EMP_ID_FLT, emp_id)
        self.click(self.SEARCH_BTN)
        self.wait_visible(self.ROW_GROUP)

    def is_result_row_with_id_visible(self, emp_id):
        return emp_id in self.driver.page_source
