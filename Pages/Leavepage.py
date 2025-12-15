import time
from logging import exception

from Pages.Basepage import BasePage
from selenium.webdriver.common.by import By

class Leave(BasePage):
    Assign_leave_locator=By.XPATH,"//a[text()='Assign Leave']"
    Employee_name_locator=By.XPATH,"//input[@placeholder='Type for hints...']"
    employee_select_locator=By.XPATH,"(//div[@role='option'])[1]"
    Leave_type_locator=By.XPATH,'//div[@class="oxd-select-text-input"]'
    select_leave_type_locator=By.XPATH,"//div[@role='listbox']//span[text()='CAN - Vacation']"
    from_date_locator=By.XPATH,'(//input[@class="oxd-input oxd-input--active"])[2]'
    to_date_locator=By.XPATH,'(//input[@class="oxd-input oxd-input--active"])[3]'
    Assign_locator=By.XPATH,'//button[@type="submit"]'
    confirm_leave_locator= By.XPATH,"(//button[@type='button'])[5]"
    from_date_header_locator=By.XPATH,"//label[text()='From Date']"

    def click_assign_leave(self):
        self.click(self.Assign_leave_locator)

    def select_Employee_name(self,name):
        try:
            self.enter_text(self.Employee_name_locator,name)
            self.click(self.Employee_name_locator)
            time.sleep(2)
            self.waits.wait_for_presence(self.employee_select_locator)
            self.click(self.employee_select_locator)
        except Exception as e:
            print(f"element not selected error is {e}")

    def select_leave_type(self):
        self.click(self.Leave_type_locator)

    def select_leave_option(self):
        self.click(self.select_leave_type_locator)

    def enter_from_date(self,date):
        self.enter_text(self.from_date_locator,date)
        self.click(self.from_date_locator)

    def enter_to_date(self,date):
        self.enter_text(self.to_date_locator,date)

    def click_assign(self):
        try:
            self.click(self.Assign_locator)
        except Exception as e:
            print(f"Assign click failed {e}")

    def confirm_leave(self):
        self.click(self.confirm_leave_locator)

