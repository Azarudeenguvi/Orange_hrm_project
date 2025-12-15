import time

from selenium.webdriver.common.by import By
from Pages.Basepage import BasePage

class Claim(BasePage):
    Claim_locator=By.XPATH,"//span[text()='Claim']"
    assign_claim_locator=By.XPATH,"(//button[@type='button'])[6]"
    employee_name_locator=By.XPATH,'//input[@placeholder="Type for hints..."]'
    employee_select_locator = By.XPATH, "(//div[@role='option'])[1]"
    event_type_locator = By.XPATH, '(//div[@class="oxd-select-text-input"])[1]'
    select_event_type_locator = By.XPATH, "//div[@role='listbox']//span[text()='Accommodation']"
    currency_type_locator = By.XPATH, '(//div[@class="oxd-select-text-input"])[2]'
    currency_select_locator = By.XPATH, "//div[@role='listbox']//span[text()='Indian Rupee']"
    create_locator=By.XPATH,"//button[text()=' Create ']"
    Assign_claim_title_locator=By.XPATH,'(//h6[@class="oxd-text oxd-text--h6 orangehrm-main-title"])[1]'
    add_locator=By.XPATH,'(//button[@type="button"])[4]'
    expense_type_locator=By.XPATH,'//div[@class="oxd-select-text-input"]'
    expense_type_options_locator = By.XPATH, "//div[@role='option']"
    Date_locator=By.XPATH,'//input[@placeholder="yyyy-dd-mm"]'
    Amount_locator=By.XPATH,'(//input[@class="oxd-input oxd-input--active"])[8]'
    save_button_locator=By.XPATH,'//button[@type="submit"]'
    record_found_locator=By.XPATH,"//span[text()='(1) Record Found']"
    submit_button_locator=By.XPATH,"//button[text()=' Submit ']"
    back_button_locator=By.XPATH,'(//button[@type="button"])[4]'
    loader_locator = (By.CLASS_NAME, "oxd-form-loader")

    def click_claim_menu(self):
        self.click(self.Claim_locator)

    def validate_claim_screen(self):
        return self.url_validation('viewAssignClaim')

    def click_assign_claim(self):
        self.click(self.assign_claim_locator)

    def validate_assign_claim_screen(self):
        return self.url_validation('assignClaim')

    def select_employee_name(self,name):
        try:
            self.enter_text(self.employee_name_locator,name)
            self.click(self.employee_name_locator)
            time.sleep(3)
            self.waits.wait_for_presence(self.employee_select_locator)
            self.click(self.employee_select_locator)
        except Exception as e:
            print(f"Employee select failed {e}")

    def select_event_type(self):
        self.click(self.event_type_locator)
        self.click(self.select_event_type_locator)

    def select_currency_type(self):
        self.click(self.currency_type_locator)
        self.click(self.currency_select_locator)

    def click_create_button(self):
        self.click(self.create_locator)

    def add_text_validate(self):
        return self.isdisplayed(self.Assign_claim_title_locator)

    def click_add(self):
        time.sleep(5)
        self.click(self.add_locator)

    def expense_type_select(self,expense_type):
        try:
            self.click(self.expense_type_locator)
            options=self.find_elements_(self.expense_type_options_locator)
            for opt in options:
                if expense_type.lower() in opt.text.lower():
                    opt.click()
                    break
        except Exception as e:
            raise Exception(f"failed to select expense type {expense_type}")

    def date_Enter(self,date):
        self.enter_text(self.Date_locator,date)

    def amount_enter(self,amount):
        self.enter_text(self.Amount_locator,amount)

    def save_button2(self):
        self.click(self.save_button_locator)

    def validate_record(self):
        return self.isdisplayed(self.record_found_locator)

    def submit_button(self):
        self.click(self.submit_button_locator)

    def valdiate_after_assign(self):
        return self.isdisplayed(self.back_button_locator)

    def wait_for_screen_load(self):
        self.waits.wait_for_invisible(self.loader_locator)




