import time
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PimPage

def test_add_and_search_employee(driver):
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    # Login
    LoginPage(driver).login("Admin", "admin123")

    # Dashboard yüklensin
    DashboardPage(driver).wait_for_loaded()

    # PIM → Add Employee
    pim = PimPage(driver)
    pim.open_add_employee()

    suffix = time.strftime("%H%M%S")
    first = "Alper{suffix}"
    last = "Test"

    emp_id = pim.add_employee(first, last)

    # Listeye dön ve arama yap
    pim.open_employee_list()

    pim.search_by_employee_id(emp_id)

    # Doğrulama
    assert pim.is_result_row_with_id_visible(emp_id), f"ID {emp_id} sonuçlarda görünmüyor."