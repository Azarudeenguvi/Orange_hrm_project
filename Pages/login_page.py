from selenium.webdriver.common.by import By
from Pages.Basepage import BasePage

class Login(BasePage):
        user_field_locator=By.NAME, 'username'
        password_field_locator=By.NAME, 'password'
        login_button_locator=By.XPATH, "//button[@type='submit']"
        invalid_credentials=By.XPATH,"//div[@class='oxd-alert-content oxd-alert-content--error']"

        def validate_field_username(self):
             is_disp=self.isdisplayed(self.user_field_locator)
             is_enab=self.isenabled(self.user_field_locator)
             return is_disp and is_enab

        def validate_field_password(self):
            is_disp=self.isdisplayed(self.password_field_locator)
            is_enab=self.isenabled(self.password_field_locator)
            return is_disp and is_enab

        def validate_login_button(self):
            return self.isenabled(self.login_button_locator)

        def enter_username(self,username):
            self.enter_text(self.user_field_locator,username)

        def enter_password(self,password):
            self.enter_text(self.password_field_locator,password)

        def click_login_btn(self):
            self.click(self.login_button_locator)

        def invalid_text(self):
            return self.get_text(self.invalid_credentials)








