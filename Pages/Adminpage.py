from Pages.Basepage import BasePage
from selenium.webdriver.common.by import By


class Admin(BasePage):

    Add_button_locator=By.XPATH,"(//button[contains(@class,'oxd-button oxd-button--medium')])[3]"
    user_role_locator=By.XPATH,'(//div[@class="oxd-select-text-input"])[1]'
    status_locator=By.XPATH,'(//div[@class="oxd-select-text-input"])[2]'
    password_locator=By.XPATH,"//label[text()='Password']/../following-sibling::div//input"
    employee_name_locator=By.XPATH,'//input[@placeholder="Type for hints..."]'
    name_peter_locator=By.XPATH,"//div[@role='listbox']//span"
    username_locator=By.XPATH,"//label[text()='Username']/../following-sibling::div//input"
    confirm_password_locator=By.XPATH,"//label[text()='Confirm Password']/../following-sibling::div//input"
    save_button_locator=By.XPATH,'//button[@type="submit"]'
    admin_locator=By.XPATH,"//div[@class='oxd-select-option']//span[text()='Admin']"
    enabled_locator=By.XPATH,"//div[@role='option']//span[text()='Enabled']"
    search_username_locator=By.XPATH,"//div[@class='oxd-form-row']//input[@class='oxd-input oxd-input--active']"
    search_button_locator=By.XPATH,'//button[@type="submit"]'
    username_validate_locator=By.XPATH,'(//div[@class="oxd-table-cell oxd-padding-cell"])[2]'
    delete_icon_locator=By.CSS_SELECTOR,"i[class='oxd-icon bi-trash']"
    yes_delete_locator=By.XPATH,'(//button[@type="button"])[10]'
    no_records_locator=By.XPATH,"//span[text()='No Records Found']"
    row_locator = By.XPATH, "//div[@role='row'][2]"
    profile_menu_locator=By.CSS_SELECTOR,".oxd-userdropdown-tab"
    logout_locator=By.XPATH,"//a[text()='Logout']"

    def validate_admin_screen(self):
        self.url_validation('admin')

    def click_add_button(self):
        self.click(self.Add_button_locator)

    def validate_add_user_screen(self):
        self.url_validation('saveSystemUser')

    def type_username(self,username):
        self.enter_text(self.username_locator,username)

    def type_password(self,password):
        self.enter_text(self.password_locator,password)

    def type_confirm_password(self,password):
        self.enter_text(self.confirm_password_locator,password)

    def click_userrole(self):
        self.click(self.user_role_locator)

    def click_admin(self):
        self.click(self.admin_locator)

    def click_status(self):
        self.click(self.status_locator)

    def click_enabled(self):
        self.click(self.enabled_locator)

    def enter_free_text(self,employename):
        self.click(self.employee_name_locator)
        self.enter_text(self.employee_name_locator,employename)

    def click_employee_name(self):
        self.waits.wait_for_visible(self.name_peter_locator)
        self.click(self.name_peter_locator)

    def click_submit(self):
        self.click(self.save_button_locator)

    def search_user_name(self,username):
        self.enter_text(self.search_username_locator,username)

    def search_click(self):
        self.click(self.search_button_locator)

    def get_username(self):
        return self.get_text(self.username_validate_locator)

    def delete_click(self):
        self.click(self.delete_icon_locator)

    def yes_delete_user(self):
        self.click(self.yes_delete_locator)

    def get_no_users(self):
        return self.get_text(self.no_records_locator)

    def validate_adminpage(self,text):
        self.url_validation(text)

    def click_profile_menu(self):
        self.click(self.profile_menu_locator)

    def click_logout_button(self):
        self.click(self.logout_locator)

